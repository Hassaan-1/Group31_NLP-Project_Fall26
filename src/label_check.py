"""Label check: agreement of the human and LLM annotators with the constructed labels,
with each other, and agreement of each judge with the human labels (150-item sample).
Run after analysis.py:  python src/label_check.py  ->  results/label_check.json, results/judge_vs_human.csv"""
import json, os
import pandas as pd
from sklearn.metrics import cohen_kappa_score as ck

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D, RES = os.path.join(ROOT, 'data'), os.path.join(ROOT, 'results')
GOLD = {'correct': 'correct', 'paraphrase': 'correct', 'partial': 'partially_correct',
        'extra_claim': 'partially_correct', 'wrong_fact': 'incorrect', 'off_topic': 'incorrect'}

h = pd.read_csv(os.path.join(D, 'human_label_check_150.csv'))
l = pd.read_csv(os.path.join(D, 'llm_label_check_150.csv'))[['item_id', 'llm_label']]
m = h.merge(l, on='item_id')
m['gold'] = m.item_id.str.split('|').str[1].map(GOLD)

def pair(a, b):
    return {'agree': round(float((m[a] == m[b]).mean()), 4), 'kappa': round(float(ck(m[a], m[b])), 4)}

out = {'n': len(m),
       'human_vs_constructed': pair('human_label', 'gold'),
       'llm_vs_constructed': pair('llm_label', 'gold'),
       'human_vs_llm': pair('human_label', 'llm_label'),
       'human_vs_constructed_by_script': {s: round(float((d.human_label == d.gold).mean()), 4)
                                          for s, d in m.groupby('script')}}
json.dump(out, open(os.path.join(RES, 'label_check.json'), 'w'), indent=1)

P = pd.read_csv(os.path.join(RES, 'all_predictions.csv'))
rows = []
for (j, c), d in P[~P.judge.str.contains('pad')].groupby(['judge', 'condition']):
    d = d.merge(m[['item_id', 'human_label']], on='item_id')
    if len(d):
        rows.append(dict(judge=j, cond=c, n=len(d), agree=float((d.label == d.human_label).mean()),
                         kappa=float(ck(d.human_label, d.label.fillna('x')))))
pd.DataFrame(rows).to_csv(os.path.join(RES, 'judge_vs_human.csv'), index=False)
print(json.dumps(out, indent=1))
