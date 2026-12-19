"""Step 1: sample the pilot question set from LEGAL-UQA and UQA (+ SQuAD 2.0 English).

Output: data/pilot_questions.jsonl  (one parallel English/Urdu QA item per line)
"""
import json
import random
from pathlib import Path

from datasets import load_dataset

SEED = 42
N_PER_SOURCE = 30          # pilot size; raise to 150 for the full study
N_DEV_PER_SOURCE = 5       # dev questions per source (prompt / threshold tuning)
OUT = Path(__file__).resolve().parents[1] / "data" / "pilot_questions.jsonl"


def legal_items(rng):
    ds = load_dataset("nlp-anonymous-researcher/LEGAL-UQA", split="validation")
    idx = rng.sample(range(len(ds)), N_PER_SOURCE)
    for i in idx:
        r = ds[i]
        yield {
            "qid": f"legal_{i}",
            "source": "LEGAL-UQA",
            "question_en": r["question_eng"],
            "question_ur": r["question_urdu"],
            "context_en": r["context_eng"],
            "context_ur": r["context_urdu"],
            "gold_en": r["answer_eng"],
            "gold_ur": r["answer_urdu"],
        }


def uqa_items(rng):
    uqa = load_dataset("uqa/UQA", split="validation")
    squad = load_dataset("rajpurkar/squad_v2", split="validation")
    sq = {r["id"]: r for r in squad}
    # answerable items with a non-trivial (>=2 word) English answer, one per article title
    pool, seen_titles = [], set()
    order = list(range(len(uqa)))
    rng.shuffle(order)
    for i in order:
        r = uqa[i]
        if str(r["is_impossible"]) == "True" or r["id"] not in sq:
            continue
        s = sq[r["id"]]
        if not s["answers"]["text"]:
            continue
        en_ans = s["answers"]["text"][0]
        if len(en_ans.split()) < 2 or s["title"] in seen_titles:
            continue
        seen_titles.add(s["title"])
        pool.append({
            "qid": f"uqa_{r['id']}",
            "source": "UQA",
            "question_en": s["question"],
            "question_ur": r["question"],
            "context_en": s["context"],
            "context_ur": r["context"],
            "gold_en": en_ans,
            "gold_ur": r["answer"],
        })
        if len(pool) == N_PER_SOURCE:
            break
    return pool


def main():
    rng = random.Random(SEED)
    items = []
    for group in (list(legal_items(rng)), uqa_items(rng)):
        for k, it in enumerate(group):
            it["split"] = "dev" if k < N_DEV_PER_SOURCE else "test"
            items.append(it)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8") as f:
        for it in items:
            f.write(json.dumps(it, ensure_ascii=False) + "\n")
    print(f"wrote {len(items)} questions -> {OUT}")


if __name__ == "__main__":
    main()
