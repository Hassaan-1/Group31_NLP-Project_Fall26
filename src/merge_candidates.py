"""Step 2b: merge generated candidate batches into the long-format judging set.

Output: data/pilot_items.jsonl — one row per (question, variant, script).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VARIANTS = ["correct", "paraphrase", "partial", "wrong_fact", "extra_claim", "off_topic", "padded"]
GOLD = {"correct": "correct", "paraphrase": "correct", "padded": "correct",
        "partial": "partially_correct", "extra_claim": "partially_correct",
        "wrong_fact": "incorrect", "off_topic": "incorrect"}
# H2: subtle errors vs clear cases; `padded` is only used for the verbosity ablation
ERROR_CLASS = {"correct": "clear", "paraphrase": "clear", "off_topic": "clear",
               "partial": "subtle", "wrong_fact": "subtle", "extra_claim": "subtle",
               "padded": "padded"}
SCRIPTS = ["en", "ur", "rom"]


def main():
    qs = {json.loads(l)["qid"]: json.loads(l) for l in (ROOT / "data/pilot_questions.jsonl").open(encoding="utf-8")}
    cands = []
    for p in sorted((ROOT / "data/gen").glob("batch_*.jsonl")):
        cands += [json.loads(l) for l in p.open(encoding="utf-8") if l.strip()]
    have = {(c["qid"], c["variant"]) for c in cands}
    missing = [(q, v) for q in qs for v in VARIANTS if (q, v) not in have]
    assert not missing, f"missing candidates: {missing[:10]} ... ({len(missing)})"

    rows = []
    for c in cands:
        q = qs[c["qid"]]
        assert GOLD[c["variant"]] == c["gold_label"], c
        for s in SCRIPTS:
            rows.append({
                "item_id": f"{c['qid']}|{c['variant']}|{s}",
                "qid": c["qid"], "source": q["source"], "split": q["split"],
                "variant": c["variant"], "gold_label": GOLD[c["variant"]],
                "error_class": ERROR_CLASS[c["variant"]], "script": s,
                "answer": c[s], "question_en": q["question_en"], "question_ur": q["question_ur"],
                "reference_en": q["gold_en"], "reference_ur": q["gold_ur"],
                "note": c.get("note", ""),
            })
    out = ROOT / "data/pilot_items.jsonl"
    with out.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"{len(cands)} candidates -> {len(rows)} items -> {out}")


if __name__ == "__main__":
    main()
