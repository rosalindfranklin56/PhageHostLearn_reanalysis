import numpy as np, json, time, xgboost as xgb
from sklearn.model_selection import GroupKFold
from sklearn.metrics import roc_auc_score
X=np.load('X.npy'); y=np.load('y.npy'); meta=json.load(open('meta.json'))
strain=np.array(meta['strain']); phage=np.array(meta['phage']); order=meta['order']
M=np.array([[float(x) for x in l.split('\t')] for l in open('/mnt/user-data/uploads/7cd2fb4e-all_loci_score_matrix__1_.txt').read().strip().split('\n')])
idx={s:i for i,s in enumerate(order)}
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
res={}
for t in [1.00,0.90]:
    cl=clusters(t); g=np.array([cl[s] for s in strain]); ng=len(set(g.tolist()))
    oof=np.zeros(len(y)); t0=time.time()
    for tr,te in GroupKFold(n_splits=10).split(X,y,groups=g):
        m=xgb.XGBClassifier(max_depth=7,learning_rate=0.3,n_estimators=250,scale_pos_weight=(len(y[tr])-y[tr].sum())/y[tr].sum(),tree_method="hist",n_jobs=2,eval_metric='logloss')
        m.fit(X[tr],y[tr]); oof[te]=m.predict_proba(X[te])[:,1]
    auc=roc_auc_score(y,oof)
    hits={}
    for k in [1,3,5,10,20]:
        v=[]
        for s in set(strain.tolist()):
            msk=strain==s
            if y[msk].sum()==0: continue
            o=np.argsort(-oof[msk])[:k]; v.append(int(y[msk][o].sum()>0))
        hits[k]=float(np.mean(v))
    res[t]={'groups':ng,'auc':float(auc),'hit':hits,'secs':round(time.time()-t0,1),'n_scorable':len(v)}
    print(t,res[t],flush=True); json.dump(res,open('cv_pw_results.json','w'),indent=1)
