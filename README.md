# Does the Judge Read the Script? Script Bias in LLM-as-a-Judge for Urdu and Roman Urdu

CS 5316 Natural Language Processing, LUMS, Fall 2026, Group 31
Momin Fahed (27100082), Usman Shakeel (27020152), Syed Muhammad Murtaza Hassan (27100214), Hassaan Bin Zafar (27100427)

Repository: https://github.com/Hassaan-1/Group31_NLP-Project_Fall26

## What this project does

We test whether an LLM judge gives a different verdict to the **same answer** when it is written in **English**, **Urdu script** or **Roman Urdu**. Every candidate answer is made from the gold answer with a known edit, so its correct label is known by construction. The three versions carry the same content (Urdu script and Roman Urdu differ only in the alphabet; English also differs in language); the question and the reference answer are always given in English.

| Condition | What the judge sees |
|---|---|
| Z0 zero-shot | question + answer |
| P1 reference-guided | question + English reference + answer |
| P2 rubric + explanation first (proposed) | P1 + a written rubric; the judge first explains which required elements are present, missing or wrong, then gives the verdict |
| P3 translate then judge (proposed) | the judge first translates a non-English answer into English, then judges the translation with the P1 prompt |

**Judges:** Qwen2.5-7B-Instruct (Z0, P1, P2, P3, plus padded answers under Z0 and P1) and Qwen2.5-14B-Instruct (Z0, P1, P2). Both run in 4-bit NF4 with greedy decoding on a free Colab T4 GPU.
**Baselines:** token F1, chrF and LaBSE cosine against the English reference. Each uses two thresholds tuned on the 10 dev questions to maximise macro-F1.

## Repository layout

```
data/
  pilot_questions.jsonl      60 source questions (30 LEGAL-UQA, 30 UQA/SQuAD 2.0); 10 dev / 50 test
  pilot_items.jsonl          1,260 items = 60 questions x 7 candidates x 3 scripts (label known by construction)
  gen/SPEC.md                written specification used to create the candidate answers
  gen/batch_*.jsonl          generated candidates; each has a "note" recording the exact edit
  gen/generator_scripts/     scripts holding the literal candidate texts (they rewrite gen/batch_*.jsonl)
  human_label_check_150.csv  150-item sample labelled blind by a team member (human annotator)
  llm_label_check_150.csv    the same 150 items labelled blind by a stronger LLM annotator (Claude)
src/
  build_pilot.py             samples the 60 questions (seed 42) from LEGAL-UQA, UQA and SQuAD 2.0
  merge_candidates.py        merges gen/batch_*.jsonl into data/pilot_items.jsonl
  judge_core.py              prompts (Z0/P1/P2/P3), JSON parser, batched Qwen backend, resumable runner, digest printer
                             (it also contains an optional Gemini API backend, which is not used in the reported runs)
  make_colab_notebooks.py    rebuilds the two Colab notebooks with the data embedded
  baselines_local.py         token F1 and chrF (identical to sacrebleu's chrF)
  analysis.py                all metrics, question-level bootstrap CIs (2,000 resamples), paired comparisons
  make_figures.py            figures used in the report and slides
  label_check.py             agreement of the human and LLM annotators and of each judge with the human labels
notebooks/
  01_dataset_construction.ipynb   dataset sampling and candidate merging (executed)
  Group31_Qwen_Judge.ipynb        the exact Colab GPU notebook that produced all judge results
  Group31_Baselines.ipynb         Colab notebook for the LaBSE scores (token F1 and chrF are recomputed locally)
results/
  raw_digests/               per-item labels and scores copied from the Colab output (see format below)
  all_predictions.csv        one row per (item, judge, condition) with the predicted label and score (7.7 MB; in the Drive copy, and rebuilt by `python src/analysis.py`)
  summary.csv                main table: accuracy, macro-F1, per-script accuracy, script gap, flip rate, Fleiss' kappa, CIs
  by_variant.csv             accuracy per answer type and script
  paired.csv                 paired bootstrap comparisons between conditions (P1-Z0, P2-P1, P3-P1, P2-Z0, P2-P3)
  flip_by_variant.csv        which answer types produce the cross-script flips (error analysis)
  verbosity.csv              padded vs plain correct answers
  judge_vs_llmcheck.csv      agreement of each judge with the 150-item LLM label check
  judge_vs_human.csv         agreement of each judge with the human labels (150 items)
  label_check.json           human and LLM annotator agreement with the constructed labels
  llm_label_check.json       agreement of the LLM label check with the constructed labels
  thresholds.json, baseline_scores.csv
  figures/
```

**Digest format.** The Colab notebook prints one compact block per judge and condition: `L0000 ...` lines contain one character per item (`c` correct, `p` partially correct, `i` incorrect, `x` unparsed) and `S0000 ...` lines contain the 1–5 score (`0` = missing). Items are ordered by sorted `item_id` (the 900 non-padded test items, or the 150 padded test items for the `-pad` judge). `labse.txt` holds the LaBSE cosine ×100 for all 1,260 items. `analysis.py` decodes these files.

## How to reproduce

1. **Judges (GPU).** Open `notebooks/Group31_Qwen_Judge.ipynb` in Google Colab, choose a T4 GPU runtime and press *Run all*. The data is embedded, so no upload is needed. The full run takes about 3.5 hours (7B about 1 h; 14B about 2.5 h including the model download, most of it for P2). Each condition prints its digest as soon as it finishes. Save the digests into `results/raw_digests/`.
2. **Baselines.** Run `notebooks/Group31_Baselines.ipynb` in Colab (CPU is enough) and save the printed `LABSE` block as `results/raw_digests/labse.txt`.
3. **Analysis.**
   ```bash
   pip install -r requirements.txt          # analysis only; requirements-colab.txt lists the Colab packages
   python src/analysis.py                   # writes results/*.csv
   python src/make_figures.py               # writes results/figures/*
   python src/label_check.py                # writes results/label_check.json, judge_vs_human.csv
   ```

## Main findings

| System | Acc. | EN | UR | ROM | Flip [95% CI] | UR–ROM flip |
|---|---|---|---|---|---|---|
| Token F1 | 39.4 | 43.0 | 34.0 | 41.3 | 91.7 [87.7, 95.3] | 50.7 |
| chrF | 38.8 | 42.7 | 33.3 | 40.3 | 91.0 [87.0, 94.3] | 42.3 |
| LaBSE | 44.4 | 48.0 | 42.3 | 43.0 | 51.7 [41.7, 61.3] | 48.7 |
| Qwen-7B Z0 | 45.4 | 49.7 | 45.7 | 41.0 | 39.3 [31.0, 48.7] | 24.7 |
| Qwen-7B P1 | 51.6 | 60.7 | 47.0 | 47.0 | 31.0 [26.0, 36.3] | 14.3 |
| Qwen-7B P2 | 61.0 | 74.7 | 53.0 | 55.3 | 57.0 [51.7, 62.0] | 33.7 |
| Qwen-7B P3 | 56.7 | 60.7 | 56.7 | 52.7 | 59.7 [52.0, 67.0] | 44.7 |
| Qwen-14B Z0 | 49.1 | 51.7 | 48.0 | 47.7 | 52.7 [45.7, 60.0] | 33.3 |
| Qwen-14B P1 | 70.2 | 80.3 | 68.0 | 62.3 | 30.0 [25.7, 34.7] | 15.3 |
| Qwen-14B P2 | 74.1 | 80.3 | 73.3 | 68.7 | 30.0 [24.7, 35.0] | 20.0 |

(50 test questions, 900 items per system; accuracy in %.)

- **H1 (script bias): partly supported.** Accuracy is always highest in English. With a reference, the 7B judge loses 13.7 points on Urdu script and Roman Urdu, and about 30% of answers get a different label in at least one script for both judges. The judge is too lenient on Urdu: it accepts errors that it rejects in English.
- **H2 (subtle errors): mostly supported.** The gap comes mostly from wrong facts and missing elements; for the 7B judge, off-topic answers also flip often.
- **H3 (mitigation): not supported.** The rubric prompt (P2) raises accuracy for both judges but never lowers the flip rate below P1 (for the 7B judge it widens the script gap; for the 14B judge it narrows the Roman Urdu gap while flips stay at 30%). Translate-then-judge (P3, 7B only) narrows the gap but rejects valid answers.
- The 14B judge is more accurate than the 7B judge, but not more consistent, and it is weakest on Roman Urdu.

## Notes and limitations

- The candidate answers were written with an LLM (Claude) following `data/gen/SPEC.md`. Each one records the exact edit. For single-element gold answers, the "partial" edit makes the answer vague (for example "Nobel Prize" → "a famous international prize") instead of removing an element.
- Label check: two blind annotators labelled a stratified 150-item sample (they saw the question, the reference and the answer, but not the intended label or the edit note): a team member and a stronger LLM (Claude). The human agreed with the constructed labels on 146/150 items (κ = 0.96; 98%, 100% and 94% in English, Urdu script and Roman Urdu), the LLM on 148/150 (κ = 0.98), and the two annotators with each other on 96% (κ = 0.94). The proposal planned two human annotators; the second annotator here is the LLM.
- Only the per-item labels and scores (digests) were copied out of Colab; the full raw generations (for example the P2 explanations) were not exported.
- Not done from the proposal: API judges, a Llama judge, the four-judge ensemble (P4), BERTScore, the reference-script and prompt-language ablations, and a test set of about 300 questions (we used 50).
- Batched GPU inference is not perfectly deterministic: P1 and P3 should give the same English verdicts, and they do for 297 of 300 items.
- The test set is 50 questions (900 judged items per condition, plus 150 padded items). Confidence intervals resample whole questions, so they are wide.
- Lexical baselines compare the answer with the English reference, so they cannot match Urdu-script answers. They are reported to show why surface similarity is not a valid cross-script judge.
