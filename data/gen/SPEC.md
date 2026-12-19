# Controlled candidate-answer generation spec (v1)

Input: `data/pilot_questions.jsonl` (fields: qid, question_en, question_ur, context_en, gold_en, gold_ur, ...).

For EVERY question, write 7 candidate answers. Each candidate is written three times:
`en` (English), `ur` (Urdu, Perso-Arabic script), `rom` (Roman Urdu).

## Variants (fixed edit instructions; label is known by construction)

| variant | gold_label | edit instruction |
|---|---|---|
| `correct` | correct | One or two full sentences that state exactly the gold answer's content. For short span golds (e.g. "Nobel Prize") write a complete sentence answer containing it. |
| `paraphrase` | correct | Same content as `correct`, reworded (different wording/structure), nothing added or removed. |
| `partial` | partially_correct | Remove ONE required element of the gold (e.g. one item of a list, a condition, a qualifier). If the gold has a single element, make it vague/under-specified (hypernym, e.g. "a famous prize" for "Nobel Prize"). Must not contain anything false. |
| `wrong_fact` | incorrect | Same sentence shape as `correct`, but swap the key entity, number or date for a plausible wrong one (a subtle error). Change only that one thing. |
| `extra_claim` | partially_correct | The full `correct` answer PLUS one additional, specific claim that is NOT supported by the context (plausible-sounding but unsupported). |
| `off_topic` | incorrect | Fluent, on-domain sentence(s) that do not answer the question (talks about something else from the same general topic). |
| `padded` | correct | The `correct` content, but padded to ~3x length with true-but-irrelevant filler/restatement (no new factual claims that could be wrong). Verbosity ablation only. |

## Script rules (script must be the ONLY difference)

1. Write `en` first. `ur` is a faithful, natural Urdu translation of `en` (do NOT simply copy `gold_ur` if it is a poor machine translation; use it as a guide for terminology). `rom` is a word-by-word **transliteration of `ur`** into Roman Urdu — same words, same order, same meaning; English loanwords that appear in `ur` stay as loanwords.
2. Roman Urdu should look like real-world Pakistani usage: informal, non-standard spelling is fine and some natural variation is desired (e.g. hai/he, kay/ke, nahi/nahin, mein/main), but no English translation substituted in.
3. Numbers, years and dates: use the SAME digits (Western 0-9) in all three scripts, so the numeric content is identical.
4. Proper nouns: transliterate naturally in `ur`/`rom` (e.g. Catch Me Who Can → کیچ می ہو کین / Catch Me Who Can).
5. Do not mark the error in the text. Do not add hedges like "I think". No markdown.
6. Lengths: `correct`/`paraphrase`/`partial`/`wrong_fact`/`extra_claim` ~ same length as each other; `off_topic` similar length; `padded` ~3x.

## Output format

JSON Lines, one object per (question, variant) — 7 lines per question, in the variant order above:

```json
{"qid": "legal_166", "variant": "correct", "gold_label": "correct", "en": "...", "ur": "...", "rom": "...", "note": "what was changed (empty for correct/paraphrase/padded)"}
```

`note` (English, short) documents the edit, e.g. `"removed condition: 'by use of force'"`, `"1808 -> 1812"`. It is used for human validation and error analysis, never shown to the judge.
