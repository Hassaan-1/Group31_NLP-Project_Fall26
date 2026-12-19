"""Rebuilds the two self-contained Colab notebooks (data embedded) from data/pilot_items.jsonl and src/judge_core.py."""
import json, gzip, base64, sys, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC=os.path.join(ROOT,'data','pilot_items.jsonl')
keep=['item_id','qid','source','split','variant','gold_label','error_class','script','answer','question_en','reference_en']
items=[{k:json.loads(l)[k] for k in keep} for l in open(SRC,encoding='utf-8')]
blob=base64.b64encode(gzip.compress(json.dumps(items,ensure_ascii=False).encode(), mtime=0)).decode()
core=open(os.path.join(ROOT,'src','judge_core.py')).read()
data_cell=f'''import json, gzip, base64
ITEMS = json.loads(gzip.decompress(base64.b64decode("{blob}")).decode())
print(len(ITEMS), "items loaded")'''
def nb(cells, gpu):
    def cell(t,src):
        d={"cell_type":t,"metadata":{},"source":src.splitlines(True)}
        if t=="code": d.update(execution_count=None,outputs=[])
        return d
    md={"kernelspec":{"name":"python3","display_name":"Python 3"},"language_info":{"name":"python"}}
    if gpu: md.update({"accelerator":"GPU","colab":{"gpuType":"T4","provenance":[]}})
    return {"nbformat":4,"nbformat_minor":0,"metadata":md,"cells":[cell("markdown" if c[0]=="md" else "code",c[1]) for c in cells]}
qwen=[('md','# Group 31 - Qwen judges (GPU): Qwen2.5-7B-Instruct and Qwen2.5-14B-Instruct\nRuns Z0, P1, P2, P3 and the padded (verbosity) items for the 7B judge, and Z0, P1 and P2 for the 14B judge, on the 50 test questions. Each condition prints a compact digest as soon as it finishes. Results: `/content/res_qwen.jsonl`.'),
 ('code','!pip -q install -U bitsandbytes\n!nvidia-smi --query-gpu=name,memory.total --format=csv'),
 ('code',data_cell),('code',core),
 ('code','TEST = [it for it in ITEMS if it["split"]=="test" and it["variant"]!="padded"]\nPAD  = [it for it in ITEMS if it["split"]=="test" and it["variant"]=="padded"]\nOUT = "/content/res_qwen.jsonl"\nprint(len(TEST), len(PAD))'),
 ('code','J = "qwen2.5-7b"\nbe = HFBackend("Qwen/Qwen2.5-7B-Instruct")\nimport torch, transformers; print(torch.__version__, transformers.__version__, torch.cuda.get_device_name(0))'),
 ('code','run_hf(be, J, TEST, "P1", OUT, bs=16); print_digest(OUT, TEST, J, "P1")'),
 ('code','run_hf(be, J, TEST, "Z0", OUT, bs=16); print_digest(OUT, TEST, J, "Z0")'),
 ('code','run_hf(be, J, TEST, "P2", OUT, bs=8); print_digest(OUT, TEST, J, "P2")'),
 ('code','for c in ["P1", "Z0"]:\n    run_hf(be, J + "-pad", PAD, c, OUT, bs=8); print_digest(OUT, PAD, J + "-pad", c)'),
 ('code','run_hf(be, J, TEST, "P3", OUT, bs=8); print_digest(OUT, TEST, J, "P3")'),
 ('code','import gc\ndel be; gc.collect(); torch.cuda.empty_cache()\nJ2 = "qwen2.5-14b"\nbe = HFBackend("Qwen/Qwen2.5-14B-Instruct")'),
 ('code','run_hf(be, J2, TEST, "P1", OUT, bs=8); print_digest(OUT, TEST, J2, "P1")'),
 ('code','run_hf(be, J2, TEST, "Z0", OUT, bs=8); print_digest(OUT, TEST, J2, "Z0")'),
 ('code','run_hf(be, J2, TEST, "P2", OUT, bs=4); print_digest(OUT, TEST, J2, "P2")'),
]
gem=[('md','# Group 31 - Baselines (token F1, chrF, LaBSE)'),
 ('code','!pip -q install -U sacrebleu sentence-transformers '),
 ('code',data_cell),('code',core),
 ('code','''import re, string, numpy as np
from collections import Counter
from sacrebleu.metrics import CHRF
_P=set(string.punctuation)|set("۔،؟؛«»“”‘’"); _chrf=CHRF()
def toks(t):
    t="".join(ch for ch in t.lower() if ch not in _P)
    return [w for w in re.split(r"\\s+",t) if w and w not in {"a","an","the"}]
def tf1(p,r):
    p,r=toks(p),toks(r); c=sum((Counter(p)&Counter(r)).values())
    return 0.0 if c==0 else 2*(c/len(p))*(c/len(r))/((c/len(p))+(c/len(r)))
from sentence_transformers import SentenceTransformer
m=SentenceTransformer("sentence-transformers/LaBSE")
S=sorted(ITEMS,key=lambda x:x["item_id"])
a=m.encode([x["answer"] for x in S],batch_size=32,normalize_embeddings=True)
b=m.encode([x["reference_en"] for x in S],batch_size=32,normalize_embeddings=True)
lab=(a*b).sum(1)
rows=[(tf1(x["answer"],x["reference_en"]), _chrf.sentence_score(x["answer"],[x["reference_en"]]).score/100, float(l)) for x,l in zip(S,lab)]
print("BASELINES n=",len(rows))
for k in range(0,len(rows),20):
    print("B%04d "%k + ";".join("%.3f,%.3f,%.3f"%r for r in rows[k:k+20]))
print("END")'''),
]
json.dump(nb(qwen,True),open(os.path.join(ROOT,'notebooks','Group31_Qwen_Judge.ipynb'),'w'),ensure_ascii=False)
base=[('md','# Group 31 - Baselines: token F1, chrF and LaBSE (Colab, CPU is enough)\nPrints all three similarity scores for the 1,260 items and a compact LaBSE block that `src/analysis.py` reads. Thresholds are tuned locally on the dev split by `src/analysis.py`.')]+gem[1:5]+[('code',"Q = ''.join('%02d' % min(99, max(0, int(round(float(r[2]) * 100)))) for r in rows)\nprint('LABSE', len(rows))\nfor k in range(0, len(Q), 100): print('X%04d' % (k // 2), Q[k:k+100])\nprint('END')")]
json.dump(nb(base,False),open(os.path.join(ROOT,'notebooks','Group31_Baselines.ipynb'),'w'),ensure_ascii=False)
print(len(blob))
