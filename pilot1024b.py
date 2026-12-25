import itertools,time,sys
import numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy import sparse

def decide(n,t,tl=120,seed=0):
    rng=np.random.default_rng(seed)
    triples=list(itertools.combinations(range(n),3))
    tidx={e:i for i,e in enumerate(triples)}
    rows=[]
    for pair in itertools.combinations(range(n),2):
        idx=[tidx[e] for e in triples if pair[0] in e and pair[1] in e]
        rows.append((idx,-np.inf,1))
    for S in itertools.combinations(range(n),t+1):
        idx=[tidx[e] for e in itertools.combinations(S,3)]
        rows.append((idx,1,np.inf))
    data=[];rr=[];cc=[];lo=[];hi=[]
    for r,(idx,l,u) in enumerate(rows):
        for j in idx:data.append(1.0);rr.append(r);cc.append(j)
        lo.append(l);hi.append(u)
    A=sparse.csr_matrix((data,(rr,cc)),shape=(len(rows),len(triples)))
    obj=-(1+rng.random(len(triples))*0.1)  # maximize edges
    t0=time.time()
    res=milp(obj,integrality=np.ones(len(triples)),bounds=Bounds(0,1),
             constraints=LinearConstraint(A,lo,hi),options={'time_limit':tl,'disp':False})
    print(f"1024 n={n} alpha<={t} status={res.status} time={time.time()-t0:.1f} msg={res.message[:60]}",flush=True)
    if res.x is not None:
        E=[triples[i] for i,v in enumerate(res.x) if v>0.5]
        print(" edges",len(E),E,flush=True)
    return res

if __name__=="__main__":
    for a in sys.argv[1:]:
        n,t=map(int,a.split(":")); decide(n,t,tl=150)
