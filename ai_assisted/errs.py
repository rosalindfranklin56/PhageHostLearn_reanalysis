import json, numpy as np
y=np.load('y.npy'); M=json.load(open('meta.json'))
st=np.array(M['strain']); ph=np.array(M['phage'])
for t in ['1.0','0.9']:
    o=np.load('oof_%s.npy'%t); print('===== threshold',t,'=====')
    # operating point: call the top 5 phages per strain positive
    TP=FP=FN=0; firstrank=[]
    for s in set(st.tolist()):
        m=st==s; sc=o[m]; yy=y[m]
        top=np.argsort(-sc)[:5]
        TP+=int(yy[top].sum()); FP+=5-int(yy[top].sum()); FN+=int(yy.sum()-yy[top].sum())
        if yy.sum():
            r=np.where(yy[np.argsort(-sc)]==1)[0]
            firstrank.append(int(r[0])+1)
    print('top-5 operating point: TP %d  FP %d  FN %d'%(TP,FP,FN))
    print('  precision %.3f  recall of spot-positives %.3f'%(TP/(TP+FP),TP/(TP+FN)))
    fr=np.array(firstrank)
    print('  rank of first true positive: median %d, mean %.1f, worst %d'%(np.median(fr),fr.mean(),fr.max()))
    print('  strains whose first hit is beyond rank 10: %d/%d'%(int((fr>10).sum()),len(fr)))
    print('  score: spot-positive mean %.3f vs spot-negative mean %.3f'%(o[y==1].mean(),o[y==0].mean()))
    # is the ranking driven by the phage's global host range?
    P=sorted(set(ph.tolist()))
    ms=np.array([o[ph==p].mean() for p in P]); hr=np.array([y[ph==p].mean() for p in P])
    print('  corr(mean predicted score per phage, that phage overall spot-positive rate) = %.3f'
          %np.corrcoef(ms,hr)[0,1])
    S=sorted(set(st.tolist()))
    msS=np.array([o[st==s].mean() for s in S]); hrS=np.array([y[st==s].mean() for s in S])
    print('  same, per strain = %.3f'%np.corrcoef(msS,hrS)[0,1])
