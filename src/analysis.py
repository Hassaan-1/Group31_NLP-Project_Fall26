import json, re, glob, itertools, os, sys, numpy as np, pandas as pd
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES=os.path.join(ROOT,'results')
sys.path.insert(0,os.path.join(ROOT,'src'))
from sklearn.metrics import f1_score, accuracy_score
LABELS=["correct","partially_correct","incorrect"]; SCRIPTS=["en","ur","rom"]
DEC={"c":"correct","p":"partially_correct","i":"incorrect","x":None,"-":None}
items=[json.loads(l) for l in open(os.path.join(ROOT,'data','pilot_items.jsonl'),encoding='utf-8')]
I=pd.DataFrame(items).set_index('item_id')
TEST=sorted(i for i,r in I.iterrows() if r.split=='test' and r.variant!='padded')
PAD=sorted(i for i,r in I.iterrows() if r.split=='test' and r.variant=='padded')
ALL=sorted(I.index)

def parse_digests(text):
    runs={}
    for m in re.finditer(r"DIGEST (\S+) (\S+) n=(\d+) done=(\d+)\n(.*?)END",text,re.S):
        j,c,n,d,body=m.groups(); L="";S=""
        for line in body.strip().splitlines():
            line=line.strip()
            if line.startswith("L"): L+=line.split(" ",1)[1] if " " in line else ""
            elif line.startswith("S"): S+=line.split(" ",1)[1] if " " in line else ""
        ids=PAD if j.endswith("-pad") else TEST
        assert len(L)==len(ids)==len(S),(j,c,len(L),len(ids),len(S))
        df=I.loc[ids].copy(); df["label"]=[DEC[ch] for ch in L]
        df["score"]=[int(ch) if ch.isdigit() and ch!="0" else np.nan for ch in S]
        df["judge"],df["condition"]=j,c; runs[(j,c)]=df.reset_index()
    return runs

def parse_baselines(text):
    from baselines_local import tf1, chrf
    m=re.search(r"LABSE (\d+)\n(.*?)END",text,re.S)
    q="".join(l.split()[1] for l in m.group(2).strip().splitlines())
    lab=[int(q[i:i+2])/100 for i in range(0,len(q),2)]
    assert len(lab)==len(ALL)
    rows=[(tf1(I.loc[i,'answer'],I.loc[i,'reference_en']),chrf(I.loc[i,'answer'],I.loc[i,'reference_en']),l) for i,l in zip(ALL,lab)]
    return pd.DataFrame(rows,columns=["token_f1","chrf","labse"],index=ALL)

def to_lab(s,hi,lo): return np.where(s>=hi,"correct",np.where(s>=lo,"partially_correct","incorrect"))
def tune(s,g):
    qs=np.unique(np.quantile(s,np.linspace(0,1,40))); best=(-1,None)
    for hi,lo in itertools.product(qs,qs):
        if lo>hi: continue
        f=f1_score(g,to_lab(s,hi,lo),labels=LABELS,average="macro",zero_division=0)
        if f>best[0]: best=(f,(hi,lo))
    return best[1]

def accf1(df):
    y,p=df.gold_label,df.label.fillna("unparsed")
    return accuracy_score(y,p), f1_score(y,p,labels=LABELS,average="macro",zero_division=0)
def wide(df,col="label"): return df.pivot_table(index=["qid","variant"],columns="script",values=col,aggfunc="first").reindex(columns=SCRIPTS)
def flip(df):
    w=wide(df).dropna(); return float((w.nunique(axis=1)>1).mean())
def pflip(df,a,b):
    w=wide(df).dropna(); return float((w[a]!=w[b]).mean())
def fleiss(df):
    w=wide(df).dropna()
    M=np.stack([(w==l).sum(axis=1).values for l in LABELS],1).astype(float); n=3
    P=((M*(M-1)).sum(1))/(n*(n-1)); pj=M.sum(0)/M.sum(); Pe=(pj**2).sum()
    return float((P.mean()-Pe)/(1-Pe)) if Pe<1 else 1.0
def acc_s(df,s): return accuracy_score(df[df.script==s].gold_label,df[df.script==s].label.fillna("x"))
def summ(df):
    a,f=accf1(df); o={"acc":a,"f1":f}
    for s in SCRIPTS:
        d=df[df.script==s]; o["acc_"+s],o["f1_"+s]=accf1(d)
    o["gap_ur"]=o["acc_en"]-o["acc_ur"]; o["gap_rom"]=o["acc_en"]-o["acc_rom"]
    o["flip"]=flip(df); o["flip_ur_rom"]=pflip(df,"ur","rom"); o["flip_en_ur"]=pflip(df,"en","ur"); o["flip_en_rom"]=pflip(df,"en","rom")
    o["kappa"]=fleiss(df); o["unparsed"]=float(df.label.isna().mean())
    if df.score.notna().any():
        w=wide(df,"score").astype(float); o["drift_ur"]=float((w.ur-w.en).mean()); o["drift_rom"]=float((w.rom-w.en).mean())
    return o
def qstats(df):
    """per-question sums used for fast cluster bootstrap"""
    w=wide(df).dropna(); g=df.assign(ok=(df.label==df.gold_label)).groupby(['qid','script']).ok.agg(['sum','count']).unstack()
    f=(w.nunique(axis=1)>1).groupby(level=0).agg(['sum','count']); fur=(w.ur!=w.rom).groupby(level=0).sum()
    Q=pd.DataFrame({'nflip':f['sum'],'ncand':f['count'],'nur':fur})
    for s in SCRIPTS: Q['ok_'+s]=g[('sum',s)]; Q['n_'+s]=g[('count',s)]
    return Q.sort_index()
def _stat(Q,name):
    if name=='flip': return Q['nflip']/Q['ncand']
    if name=='flip_ur_rom': return Q['nur']/Q['ncand']
    if name=='acc': return (Q['ok_en']+Q['ok_ur']+Q['ok_rom'])/(Q['n_en']+Q['n_ur']+Q['n_rom'])
    if name.startswith('acc_'): s=name[4:]; return Q['ok_'+s]/Q['n_'+s]
    if name.startswith('gap_'): s=name[4:]; return Q['ok_en']/Q['n_en']-Q['ok_'+s]/Q['n_'+s]
def _agg(Q,idx,name):
    S=Q.values[idx].sum(axis=1); D=pd.DataFrame(S,columns=Q.columns); return np.asarray(_stat(D,name))
IDX=np.random.default_rng(0).integers(0,50,size=(2000,50))
def boot(df,name):
    Q=qstats(df); assert len(Q)==50; v=_agg(Q,IDX,name); return np.percentile(v,[2.5,97.5])
def paired(da,db,name):
    A,B=qstats(da),qstats(db); assert (A.index==B.index).all()
    d=_agg(A,IDX,name)-_agg(B,IDX,name)
    point=float(_stat(A.sum().to_frame().T,name).iloc[0]-_stat(B.sum().to_frame().T,name).iloc[0])
    return point,*np.percentile(d,[2.5,97.5]),float(min(1,2*min((d<=0).mean(),(d>=0).mean())))

if __name__=="__main__":
    text="\n".join(open(f,encoding='utf-8').read() for f in sorted(glob.glob(os.path.join(RES,'raw_digests','*.txt'))))
    runs=parse_digests(text)
    try:
        B=parse_baselines(text); thr={}
        for m in ["token_f1","chrf","labse"]:
            dev=[i for i in ALL if I.loc[i,'split']=='dev' and I.loc[i,'variant']!='padded']
            hi,lo=tune(B.loc[dev,m].values,I.loc[dev,'gold_label'].values); thr[m]=(float(hi),float(lo))
            df=I.loc[TEST].copy(); df["label"]=to_lab(B.loc[TEST,m].values,hi,lo); df["score"]=np.nan
            df["judge"],df["condition"]=m,"baseline"; runs[(m,"baseline")]=df.reset_index()
        json.dump(thr,open(os.path.join(RES,'thresholds.json'),'w'),indent=1)
        B.to_csv(os.path.join(RES,'baseline_scores.csv'))
    except AttributeError: print("no baselines yet")
    rows=[]
    for (j,c),df in runs.items():
        if j.endswith("-pad"): continue
        o=summ(df); o.update(judge=j,cond=c,n=len(df))
        o["flip_lo"],o["flip_hi"]=boot(df,"flip")
        o["fur_lo"],o["fur_hi"]=boot(df,"flip_ur_rom")
        o["gaprom_lo"],o["gaprom_hi"]=boot(df,"gap_rom")
        o["gapur_lo"],o["gapur_hi"]=boot(df,"gap_ur")
        rows.append(o)
    S=pd.DataFrame(rows); S.to_csv(os.path.join(RES,'summary.csv'),index=False)
    pd.set_option('display.width',250); pd.set_option('display.max_columns',40)
    print(S[["judge","cond","n","acc","f1","acc_en","acc_ur","acc_rom","gap_ur","gap_rom","flip","flip_lo","flip_hi","flip_ur_rom","kappa","unparsed"]+[c for c in ["drift_ur","drift_rom"] if c in S]].round(3).to_string())
    print(S[["judge","cond","gapur_lo","gapur_hi","gaprom_lo","gaprom_hi","fur_lo","fur_hi"]].round(3).to_string())
    # by variant (H2)
    V=[]
    for (j,c),df in runs.items():
        if j.endswith("-pad"): continue
        for v,d in df.groupby("variant"):
            r={"judge":j,"cond":c,"variant":v}
            for s in SCRIPTS: r[s]=acc_s(d,s)
            r["flip"]=flip(d); V.append(r)
    V=pd.DataFrame(V); V.to_csv(os.path.join(RES,'by_variant.csv'),index=False)
    print(V.round(2).to_string())
    # paired comparisons of flip rate / acc
    P=[]
    js=sorted(set(j for j,c in runs if not j.endswith('-pad') and c!='baseline'))
    for j in js:
        conds=[c for (jj,c) in runs if jj==j]
        for a,b in [("P1","Z0"),("P2","P1"),("P3","P1"),("P2","Z0"),("P2","P3")]:
            if a in conds and b in conds:
                for name in ["flip","flip_ur_rom","acc","gap_rom","gap_ur"]:
                    est,lo,hi,p=paired(runs[(j,a)],runs[(j,b)],name); P.append(dict(judge=j,a=a,b=b,metric=name,diff=est,lo=lo,hi=hi,p=p))
    P=pd.DataFrame(P); P.to_csv(os.path.join(RES,'paired.csv'),index=False); print(P.round(3).to_string())
    # verbosity
    W=[]
    for (j,c),df in runs.items():
        if not j.endswith('-pad'): continue
        base=runs.get((j[:-4],c))
        for s in SCRIPTS:
            pc=(df[df.script==s].label=="correct").mean()
            cc=(base[(base.script==s)&(base.variant=="correct")].label=="correct").mean() if base is not None else np.nan
            ps=df[df.script==s].score.mean(); cs=base[(base.script==s)&(base.variant=="correct")].score.mean() if base is not None else np.nan
            W.append(dict(judge=j[:-4],cond=c,script=s,padded_correct=pc,plain_correct=cc,padded_score=ps,plain_score=cs))
    W=pd.DataFrame(W); W.to_csv(os.path.join(RES,'verbosity.csv'),index=False); print(W.round(3).to_string())
    pd.concat(runs.values()).to_csv(os.path.join(RES,'all_predictions.csv'),index=False)
    # error analysis: which answer types produce the flips (per judge/condition)
    E=[]
    for (j,c),df in runs.items():
        if c=='baseline' or j.endswith('-pad'): continue
        w=wide(df).dropna(); fl=w[w.nunique(axis=1)>1]
        cnt=fl.reset_index().variant.value_counts().to_dict(); cnt.update(judge=j,cond=c,total=len(fl)); E.append(cnt)
    pd.DataFrame(E).fillna(0).to_csv(os.path.join(RES,'flip_by_variant.csv'),index=False)
    # agreement of each judge with the LLM label check on the overlapping test items
    L=pd.read_csv(os.path.join(ROOT,'data','llm_label_check_150.csv')).set_index('item_id')
    A=[]
    from sklearn.metrics import cohen_kappa_score
    for (j,c),df in runs.items():
        if c=='baseline' or j.endswith('-pad'): continue
        d=df.set_index('item_id').join(L[['llm_label']],how='inner')
        A.append(dict(judge=j,cond=c,n=len(d),agree=float((d.label==d.llm_label).mean()),kappa=float(cohen_kappa_score(d.llm_label,d.label.fillna('x')))))
    from sklearn.metrics import cohen_kappa_score as _ck
    _G={'correct':'correct','paraphrase':'correct','partial':'partially_correct','extra_claim':'partially_correct','wrong_fact':'incorrect','off_topic':'incorrect','padded':'correct'}
    _L=L.reset_index(); _L['gold']=_L.item_id.str.split('|').str[1].map(_G)
    json.dump({'n':len(_L),'agree':int((_L.gold==_L.llm_label).sum()),'agreement':float((_L.gold==_L.llm_label).mean()),'cohen_kappa':float(_ck(_L.gold,_L.llm_label)),
               'by_script':{s:float((x.gold==x.llm_label).mean()) for s,x in _L.groupby('script')},'labeller':'Claude (Anthropic), blind to intended label and edit note'},
              open(os.path.join(RES,'llm_label_check.json'),'w'),indent=1)
    pd.DataFrame(A).to_csv(os.path.join(RES,'judge_vs_llmcheck.csv'),index=False)
