import numpy as np, json
from sklearn.model_selection import GroupKFold
from sklearn.metrics import roc_auc_score
y=np.load('y.npy'); meta=json.load(open('meta.json'))
strain=np.array(meta['strain']); phage=np.array(meta['phage']); order=meta['order']
M=np.array([[float(x) for x in l.split('\t')] for l in open('/mnt/user-data/uploads/7cd2fb4e-all_loci_score_matrix__1_.txt').read().strip().split('\n')])
oi={s:i for i,s in enumerate(order)}
def clusters(t):
    n=len(order); par=list(range(n))
    def f(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for i in range(n):
        for j in range(i+1,n):
            if M[i][j]>=t:
                a,b=f(i),f(j)
                if a!=b: par[a]=b
    return {order[i]:f(i) for i in range(n)}
def hits(sc):
    out={}
    for k in [1,5,10]:
        v=[]
        for s in set(strain.tolist()):
            m=strain==s
            if y[m].sum()==0: continue
            v.append(int(y[m][np.argsort(-sc[m])][:k].sum()>0))
        out[k]=round(float(np.mean(v)),4)
    return out
res={}
for t in [1.00,0.90]:
    cl=clusters(t); g=np.array([cl[s] for s in strain])
    pop=np.zeros(len(y)); nn=np.zeros(len(y))
    for tr,te in GroupKFold(n_splits=10).split(y,y,groups=g):
        # baseline 1: phage popularity in the training fold (strain ignored)
        pr={}
        for p in set(phage.tolist()):
            m=(phage==p); mm=m[tr] if False else np.intersect1d(np.where(m)[0],tr)
            pr[p]=y[mm].mean() if len(mm) else 0.0
        pop[te]=[pr[p] for p in phage[te]]
        # baseline 2: copy the profile of the most similar training strain
        trs=sorted(set(strain[tr].tolist()))
        lab={}
        for i in tr: lab[(strain[i],phage[i])]=y[i]
        for i in te:
            s=strain[i]; best=max(trs,key=lambda u:M[oi[s]][oi[u]])
            nn[i]=lab.get((best,phage[i]), pr[phage[i]])
    res[t]={'popularity':{'auc':round(roc_auc_score(y,pop),4),'hit':hits(pop)},
            'locus_nn'  :{'auc':round(roc_auc_score(y,nn ),4),'hit':hits(nn )}}
    print(t,json.dumps(res[t]),flush=True)
json.dump(res,open('baseline_results.json','w'),indent=1)
