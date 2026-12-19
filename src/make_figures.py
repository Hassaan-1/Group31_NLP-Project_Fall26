import pandas as pd, numpy as np, matplotlib, json, sys, os
matplotlib.use('Agg'); import matplotlib.pyplot as plt
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,'results')
FIG=os.path.join(OUT,'figures')
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'axes.spines.top':False,'axes.spines.right':False})
S=pd.read_csv(f'{OUT}/summary.csv'); V=pd.read_csv(f'{OUT}/by_variant.csv')
COL={'en':'#2E5E4E','ur':'#C9822B','rom':'#8C5BA8'}; NAME={'en':'English','ur':'Urdu script','rom':'Roman Urdu'}
JN={'qwen2.5-7b':'Qwen-7B','qwen2.5-14b':'Qwen-14B','token_f1':'Token F1','chrf':'chrF','labse':'LaBSE'}
order=[('token_f1','baseline'),('chrf','baseline'),('labse','baseline')]+[(j,c) for j in ['qwen2.5-7b','qwen2.5-14b'] for c in ['Z0','P1','P2','P3']]
rows=[S[(S.judge==j)&(S.cond==c)].iloc[0] for j,c in order if ((S.judge==j)&(S.cond==c)).any()]
lab=[f"{JN[r.judge]}\n{'' if r.cond=='baseline' else r.cond}".strip() for r in rows]
# Fig A: accuracy by script
fig,ax=plt.subplots(figsize=(7.0,2.3),dpi=300); x=np.arange(len(rows)); w=0.26
for k,s in enumerate(['en','ur','rom']):
    ax.bar(x+(k-1)*w,[r['acc_'+s] for r in rows],w,color=COL[s],label=NAME[s])
ax.axhline(1/3,ls='--',lw=0.7,color='grey'); ax.text(len(rows)-0.5,1/3+0.01,'always-one-label = 0.33',ha='right',fontsize=6,color='grey')
ax.set_xticks(x); ax.set_xticklabels(lab,fontsize=6.5); ax.set_ylabel('Accuracy'); ax.set_ylim(0,1)
ax.legend(ncol=3,fontsize=7,frameon=False,loc='upper left')
plt.tight_layout(); plt.savefig(f'{FIG}/fig_acc_by_script.pdf'); plt.savefig(f'{FIG}/fig_acc_by_script.png'); plt.close()
# Fig B: flip rates with CI
fig,ax=plt.subplots(figsize=(3.4,2.3),dpi=300)
jr=[r for r in rows if r.cond!='baseline']
x=np.arange(len(jr))
ax.bar(x-0.2,[r.flip for r in jr],0.4,color='#2E5E4E',label='any script differs',yerr=[[r.flip-r.flip_lo for r in jr],[r.flip_hi-r.flip for r in jr]],capsize=2,error_kw={'lw':0.6})
ax.bar(x+0.2,[r.flip_ur_rom for r in jr],0.4,color='#8C5BA8',label='Urdu vs Roman Urdu',yerr=[[r.flip_ur_rom-r.fur_lo for r in jr],[r.fur_hi-r.flip_ur_rom for r in jr]],capsize=2,error_kw={'lw':0.6})
ax.set_xticks(x); ax.set_xticklabels([f"{JN[r.judge].replace('Qwen-','')}\n{r.cond}" for r in jr],fontsize=6.5)
ax.set_ylabel('Verdict flip rate'); ax.set_ylim(0,1); ax.legend(fontsize=6.5,frameon=False)
plt.tight_layout(); plt.savefig(f'{FIG}/fig_flip.pdf'); plt.savefig(f'{FIG}/fig_flip.png'); plt.close()
# Fig C: by-variant accuracy heat (judges, P1)
VN={'correct':'correct','paraphrase':'paraphrase','partial':'partial','extra_claim':'extra claim','wrong_fact':'wrong fact','off_topic':'off topic'}
for j in ['qwen2.5-7b','qwen2.5-14b']:
    for c in ['P1']:
        d=V[(V.judge==j)&(V.cond==c)]
        if d.empty: continue
        d=d.set_index('variant').loc[list(VN)]
        fig,ax=plt.subplots(figsize=(3.4,2.0),dpi=300)
        M=d[['en','ur','rom']].values; im=ax.imshow(M,cmap='Greens',vmin=0,vmax=1,aspect='auto')
        for a in range(M.shape[0]):
            for b in range(3): ax.text(b,a,f"{M[a,b]:.2f}",ha='center',va='center',fontsize=6.5,color='white' if M[a,b]>0.6 else 'black')
        ax.set_xticks(range(3)); ax.set_xticklabels(['English','Urdu','Roman']); ax.set_yticks(range(6)); ax.set_yticklabels(list(VN.values()))
        ax.set_title(f'{JN[j]} {c}: accuracy by answer type',fontsize=7.5)
        plt.tight_layout(); plt.savefig(f'{FIG}/fig_variant_{j}_{c}.pdf'); plt.savefig(f'{FIG}/fig_variant_{j}_{c}.png'); plt.close()
print('figures ok')
# Fig D: variant x script heatmaps for several conditions of one judge (multi-panel)
def multi(j, conds, fname):
    ds=[V[(V.judge==j)&(V.cond==c)] for c in conds]
    if any(d.empty for d in ds): return
    fig,axs=plt.subplots(1,len(conds),figsize=(7.0,1.9),dpi=300,sharey=True)
    for ax,c,d in zip(axs,conds,ds):
        d=d.set_index('variant').loc[list(VN)]; M=d[['en','ur','rom']].values
        ax.imshow(M,cmap='Greens',vmin=0,vmax=1,aspect='auto')
        for a in range(M.shape[0]):
            for b in range(3): ax.text(b,a,f"{M[a,b]*100:.0f}",ha='center',va='center',fontsize=6.5,color='white' if M[a,b]>0.6 else 'black')
        ax.set_xticks(range(3)); ax.set_xticklabels(['EN','UR','ROM'],fontsize=6.5); ax.set_title(f"{JN[j]} {c}",fontsize=7.5)
        ax.tick_params(length=0)
    axs[0].set_yticks(range(6)); axs[0].set_yticklabels(list(VN.values()),fontsize=6.5)
    plt.tight_layout(); plt.savefig(f'{FIG}/{fname}.pdf'); plt.savefig(f'{FIG}/{fname}.png'); plt.close()
multi('qwen2.5-7b',['Z0','P1','P2','P3'],'fig_variant_7b')
multi('qwen2.5-14b',['Z0','P1','P2'],'fig_variant_14b')
print('multi ok')
