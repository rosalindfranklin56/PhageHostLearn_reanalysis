import json, csv, numpy as np, xgboost as xgb
U='/mnt/user-data/uploads/'
# host vectors for the in-vitro isolates (already mean-pooled in the deposit)
rows=list(csv.reader(open(U+'75f251b9-esm2_embeddings_loci_invitro_1.csv')))
iv_names=[r[0] for r in rows[1:]]; IV=np.array([[float(x) for x in r[1:]] for r in rows[1:]],dtype=np.float32)
# phage vectors: mean over that phage's RBPs
rows=list(csv.reader(open(U+'d3c8a0ac-esm2_embeddings_rbp.csv')))
acc={}
for r in rows[1:]: acc.setdefault(r[0],[]).append([float(x) for x in r[2:]])
pn=sorted(acc); P=np.array([np.mean(acc[p],axis=0) for p in pn],dtype=np.float32)
print('isolates',len(iv_names),'phages',len(pn),'dims',IV.shape[1],P.shape[1])
# authors' own trained model, host | phage order
b=xgb.Booster(); b.load_model('/home/claude/repo/PhageHostLearn/code/phagehostlearn_esm2_xgb.json')
X=np.hstack([np.repeat(IV,len(pn),axis=0), np.tile(P,(len(IV),1))])
s=b.predict(xgb.DMatrix(X)).reshape(len(IV),len(pn))
top5={iv_names[i]:[pn[j] for j in np.argsort(-s[i])[:5]] for i in range(len(IV))}
uniq=sorted({p for v in top5.values() for p in v})
print('unique phages across all top-5 lists:',len(uniq))
from collections import Counter
c=Counter(p for v in top5.values() for p in v)
print('most frequent in top-5:')
for p,n in c.most_common(12): print('   %-14s %d/%d'%(p,n,len(IV)))
json.dump({'top5':top5,'unique':uniq,'counts':dict(c)},open('invitro_top5.json','w'),indent=1)
