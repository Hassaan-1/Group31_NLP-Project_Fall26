import re,string,json
from collections import Counter
_P=set(string.punctuation)|set("۔،؟؛«»“”‘’")
def toks(t):
    t="".join(ch for ch in t.lower() if ch not in _P)
    return [w for w in re.split(r"\s+",t) if w and w not in {"a","an","the"}]
def tf1(p,r):
    p,r=toks(p),toks(r); c=sum((Counter(p)&Counter(r)).values())
    return 0.0 if c==0 else 2*(c/len(p))*(c/len(r))/((c/len(p))+(c/len(r)))
def chrf(hyp,ref,n=6,beta=2.0,eps=1e-16):
    # sacrebleu-style sentence chrF: whitespace removed, char n-grams 1..6, beta=2,
    # average precision/recall over orders that exist, F-beta of the averages
    h=hyp.replace(" ",""); r=ref.replace(" ","")
    ps=[];rs=[]; eff=0
    stats=[]
    for k in range(1,n+1):
        hc=Counter(h[i:i+k] for i in range(len(h)-k+1)); rc=Counter(r[i:i+k] for i in range(len(r)-k+1))
        m=sum((hc&rc).values()); stats.append((sum(hc.values()),sum(rc.values()),m))
    prec=rec=0.0; eff=0
    for hl,rl,m in stats:
        if hl>0 and rl>0:
            prec+=m/hl; rec+=m/rl; eff+=1
    if eff==0: return 0.0
    prec/=eff; rec/=eff
    if prec+rec==0: return 0.0
    b2=beta**2
    return (1+b2)*prec*rec/(b2*prec+rec)
