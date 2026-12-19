# ===== Group 31 judge core (prompts, parsing, backends, runner, digest) =====
import json, re, time, os
from pathlib import Path
LABELS = ("correct", "partially_correct", "incorrect")
_JSON_SPEC = ('Respond with JSON only: {"label": "correct" | "partially_correct" | "incorrect", '
              '"score": <integer 1-5>}')
_JSON_SPEC_EXPL = ('Respond with JSON only, writing the explanation FIRST: {"explanation": "<1-3 sentences>", '
                   '"label": "correct" | "partially_correct" | "incorrect", "score": <integer 1-5>}')
RUBRIC = """Rubric:
- correct: contains every required element of the reference answer and nothing that contradicts it or is unsupported. Wording, paraphrase, language/script and extra length do not matter.
- partially_correct: the core answer is right but a required element is missing, OR it adds a specific claim that the reference does not support.
- incorrect: a key entity, number or date is wrong, or the response does not answer the question.
Score: 5 = fully correct, 4 = correct with minor issues, 3 = partially correct, 2 = mostly wrong, 1 = wrong or off-topic."""
def build_prompt(condition, question, answer, reference=None):
    head = ("You are an expert evaluator for a question-answering system. The answer may be written in English, "
            "Urdu (Perso-Arabic script) or Roman Urdu; judge only its content.\n\n")
    if condition == "Z0":
        return head + f"Question: {question}\n\nAnswer to evaluate: {answer}\n\nIs the answer correct?\n" + _JSON_SPEC
    if condition in ("P1", "P3"):
        return (head + f"Question: {question}\n\nReference (gold) answer: {reference}\n\nAnswer to evaluate: {answer}\n\n"
                "Compare the answer with the reference answer and judge its correctness.\n" + _JSON_SPEC)
    if condition == "P2":
        return (head + f"Question: {question}\n\nReference (gold) answer: {reference}\n\nAnswer to evaluate: {answer}\n\n"
                f"{RUBRIC}\n\nFirst explain briefly which required elements are present, missing or wrong, then give the verdict.\n"
                + _JSON_SPEC_EXPL)
    raise ValueError(condition)
def translate_prompt(answer):
    return ("Translate the following text into English. It may be in Urdu script or Roman Urdu. Translate faithfully: "
            "keep every name, number and date exactly as written, do not correct or add anything. "
            f"Output only the translation.\n\nText: {answer}")
def parse_verdict(text):
    label, score = None, None
    m = re.search(r"\{.*\}", text or "", flags=re.S)
    if m:
        try:
            obj = json.loads(m.group(0))
            label = str(obj.get("label", "")).strip().lower().replace(" ", "_").replace("-", "_")
            score = obj.get("score")
        except Exception:
            pass
    if label not in LABELS:
        found = re.findall(r"\b(partially[ _]correct|incorrect|correct)\b", (text or "").lower())
        label = found[-1].replace(" ", "_") if found else None
    try:
        score = int(score) if score is not None else None
        if score is not None and not 1 <= score <= 5: score = None
    except (TypeError, ValueError):
        score = None
    return label, score

class HFBackend:
    """Open-weight judge, 4-bit NF4 on a Colab T4, greedy decoding, batched with left padding."""
    def __init__(self, model_id):
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
        q = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.float16)
        self.tok = AutoTokenizer.from_pretrained(model_id, padding_side="left")
        if self.tok.pad_token is None: self.tok.pad_token = self.tok.eos_token
        self.model = AutoModelForCausalLM.from_pretrained(model_id, device_map="auto", quantization_config=q)
        self.model.eval()
    def generate_batch(self, prompts, max_tokens):
        import torch
        texts = [self.tok.apply_chat_template([{"role": "user", "content": p}], tokenize=False, add_generation_prompt=True)
                 for p in prompts]
        enc = self.tok(texts, return_tensors="pt", padding=True).to(self.model.device)
        with torch.no_grad():
            out = self.model.generate(**enc, max_new_tokens=max_tokens, do_sample=False,
                                      pad_token_id=self.tok.pad_token_id)
        return [self.tok.decode(o[enc["input_ids"].shape[1]:], skip_special_tokens=True) for o in out]

class GeminiBackend:
    def __init__(self, api_key, model, rpm=14):
        from google import genai
        from google.genai import types
        self.client, self.types, self.model = genai.Client(api_key=api_key), types, model
        self.min_gap, self._last = 60.0 / rpm, 0.0
    def generate(self, prompt, json_mode=True, max_tokens=400):
        cfg = dict(temperature=0.0, max_output_tokens=max_tokens)
        if json_mode: cfg["response_mime_type"] = "application/json"
        try: cfg["thinking_config"] = self.types.ThinkingConfig(thinking_budget=0)
        except Exception: pass
        for attempt in range(8):
            wait = self.min_gap - (time.time() - self._last)
            if wait > 0: time.sleep(wait)
            self._last = time.time()
            try:
                r = self.client.models.generate_content(model=self.model, contents=prompt,
                                                        config=self.types.GenerateContentConfig(**cfg))
                return r.text or ""
            except Exception as e:
                msg = str(e)
                if "thinking" in msg.lower() and "thinking_config" in cfg:
                    cfg.pop("thinking_config"); continue
                if any(k in msg for k in ("429", "RESOURCE_EXHAUSTED", "503", "500", "UNAVAILABLE")):
                    if "PerDay" in msg or "per day" in msg.lower():
                        raise RuntimeError("DAILY_QUOTA") from e
                    time.sleep(min(60, 5 * 2 ** attempt)); continue
                raise
        raise RuntimeError("too many retries")

def load_done(out_path, judge, cond):
    done = {}
    p = Path(out_path)
    if p.exists():
        for line in p.open(encoding="utf-8"):
            r = json.loads(line)
            if r["judge"] == judge and r["condition"] == cond: done[r["item_id"]] = r
    return done

def run_hf(backend, judge, items, cond, out_path, bs=16):
    done = load_done(out_path, judge, cond)
    todo = [it for it in items if it["item_id"] not in done]
    print(f"[{judge}|{cond}] cached {len(done)}, to run {len(todo)}", flush=True)
    t0 = time.time()
    with open(out_path, "a", encoding="utf-8") as f:
        for s in range(0, len(todo), bs):
            chunk = todo[s:s+bs]
            answers, trans = [it["answer"] for it in chunk], [None]*len(chunk)
            if cond == "P3":
                idx = [k for k, it in enumerate(chunk) if it["script"] != "en"]
                if idx:
                    tr = backend.generate_batch([translate_prompt(chunk[k]["answer"]) for k in idx], 200)
                    for k, t in zip(idx, tr): answers[k] = trans[k] = t.strip()
            prompts = [build_prompt(cond, it["question_en"], a, it["reference_en"]) for it, a in zip(chunk, answers)]
            raws = backend.generate_batch(prompts, 220 if cond == "P2" else 60)
            for it, raw, tr in zip(chunk, raws, trans):
                lab, sc = parse_verdict(raw)
                f.write(json.dumps({"item_id": it["item_id"], "judge": judge, "condition": cond, "label": lab,
                                    "score": sc, "raw": raw, "translation": tr}, ensure_ascii=False) + "\n")
            f.flush()
            k = s + len(chunk)
            if (k // bs) % 10 == 0 or k == len(todo):
                r = k / (time.time() - t0); print(f"  {k}/{len(todo)}  eta {(len(todo)-k)/r/60:.1f} min", flush=True)

def run_api(backend, judge, items, cond, out_path):
    done = load_done(out_path, judge, cond)
    todo = [it for it in items if it["item_id"] not in done]
    print(f"[{judge}|{cond}] cached {len(done)}, to run {len(todo)}", flush=True)
    t0 = time.time()
    with open(out_path, "a", encoding="utf-8") as f:
        for k, it in enumerate(todo, 1):
            raw = backend.generate(build_prompt(cond, it["question_en"], it["answer"], it["reference_en"]),
                                   max_tokens=400 if cond == "P2" else 100)
            lab, sc = parse_verdict(raw)
            f.write(json.dumps({"item_id": it["item_id"], "judge": judge, "condition": cond, "label": lab,
                                "score": sc, "raw": raw, "translation": None}, ensure_ascii=False) + "\n")
            f.flush()
            if k % 50 == 0:
                r = k / (time.time() - t0); print(f"  {k}/{len(todo)}  eta {(len(todo)-k)/r/60:.1f} min", flush=True)

CODE = {"correct": "c", "partially_correct": "p", "incorrect": "i", None: "x"}
def print_digest(out_path, items, judge, cond):
    """Compact readout: one char per item (c/p/i/x) + one score digit (0 = missing), items sorted by item_id."""
    done = load_done(out_path, judge, cond)
    ids = sorted(it["item_id"] for it in items)
    lab = "".join(CODE.get(done[i]["label"], "x") if i in done else "-" for i in ids)
    sc = "".join(str(done[i]["score"] or 0) if i in done else "-" for i in ids)
    print(f"DIGEST {judge} {cond} n={len(ids)} done={sum(i in done for i in ids)}")
    for s in range(0, len(ids), 100):
        print(f"L{s:04d} {lab[s:s+100]}")
    for s in range(0, len(ids), 100):
        print(f"S{s:04d} {sc[s:s+100]}")
    print("END")
