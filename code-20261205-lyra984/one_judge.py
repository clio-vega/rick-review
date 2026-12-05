"""REVIEW 2026-12-05 c2 (Lyra 984/985). Extends reviews/code-20261204-lyra981/temporal_drift.py:
drift MODE co|one, ARRIVAL iid|trend, design adj-rp (random presentation order, arrival-order pairing),
brackets at lam_max 0.5 and 0.9. Assumption 1 holds throughout. Usage: python3 one_judge.py R"""
import sys, numpy as np
R=int(sys.argv[1]) if len(sys.argv)>1 else 500
N,Q,ALPHA,LAM,J=2000,5,0.05,0.5,0.4
TH=np.log(1/ALPHA)
def base(theta): return 0.30+0.5*(theta-0.5), 0.35+0.5*(theta-0.5)
def drift(scn,rng):
    s=np.arange(N)
    if scn=='none': return np.zeros(N),[]
    if scn=='step1':
        tau=int(rng.integers(1,N)); return J*(s>=tau),[tau]
    if scn=='step4':
        taus=np.sort(rng.choice(np.arange(1,N),4,replace=False)); d=np.zeros(N)
        for k,tau in enumerate(taus): d+=(J if k%2==0 else -J)*(s>=tau)
        return d,list(taus)
def cells(*keys):
    D={}
    for s in range(N): D.setdefault(tuple(k[s] for k in keys),[]).append(s)
    return list(D.values())
def run(rng,mode,arrival,scn,BLOCK):
    theta=rng.random(N)
    if arrival=='trend': theta=np.sort(theta)   # time index = arrival; difficulty rises with time
    bi,bj=base(theta); k=np.minimum((theta*Q).astype(int),Q-1)
    eps=np.array([max(np.ptp(bi[k==q]),np.ptp(bj[k==q]))/2 if (k==q).any() else 0 for q in range(Q)])
    d,taus=drift(scn,rng)
    pi=np.clip(bi+d,0.02,0.98); pj=np.clip(bj+(d if mode=='co' else 0),0.02,0.98)
    block=np.arange(N)//BLOCK
    ep=np.searchsorted(np.array(taus,dtype=int),np.arange(N),side='right') if taus else np.zeros(N,int)
    # adj-rp: the presentation order is a uniform permutation of the ITEMS; slot s (time) is judged on item perm[s].
    perm=rng.permutation(N)
    out={}
    for name in ['adj','rand','adjcut','adj-rp']:
        if name=='adj-rp':
            PI,PJ,K=np.clip(bi[perm]+d,0.02,0.98),np.clip(bj[perm]+(d if mode=='co' else 0),0.02,0.98),k[perm]
        else: PI,PJ,K=pi,pj,k
        Wi=(rng.random(N)<PI).astype(float); Wj=(rng.random(N)<PJ).astype(float)
        cs=cells(K,block,ep) if name=='adjcut' else cells(K,block)
        pairs=[]
        for c in cs:
            c=list(rng.permutation(c)) if name=='rand' else c
            for a in range(0,len(c)-1,2): pairs.append((c[a],c[a+1]))
        pairs.sort(key=lambda p:max(p))
        lM=best=0.0; lC={0.5:0.0,0.9:0.0}
        for s,u in pairs:
            dl=2*eps[K[s]]**2; lm=min(LAM,1/(1+2*dl))
            lM+=np.log1p(lm*((Wi[s]-Wi[u])*(Wj[s]-Wj[u])-2*dl)); best=max(best,lM)
            b=max(0.0,(PI[s]-PI[u])*(PJ[s]-PJ[u])-2*dl)
            for L in lC: lC[L]+=np.log1p(L*b)
        out[name]=(best>=TH, min(1,ALPHA*np.exp(lC[0.5])), min(1,ALPHA*np.exp(lC[0.9])))
    return out
if __name__=='__main__':
    print(f"R={R} N={N} Q={Q} bet lam={LAM} alpha={ALPHA} J={J}; Type-I [bracket lam_max=0.5 | 0.9]",flush=True)
    configs=[('co','iid','step1',500),('co','iid','step4',500),('one','iid','none',500),('one','iid','step1',500),
             ('one','iid','step4',500),('one','trend','step4',500),('one','trend','none',500),('one','iid','step4',20)]
    for ci,(mode,arr,scn,B) in enumerate(configs):
        ss=np.random.SeedSequence([20261205,ci])
        res=[run(np.random.default_rng(c),mode,arr,scn,B) for c in ss.spawn(R)]
        row=[]
        for dn in ['adj','rand','adjcut','adj-rp']:
            row.append(f"{dn}={np.mean([r[dn][0] for r in res]):.3f}[{np.mean([r[dn][1] for r in res]):.3f}|{np.mean([r[dn][2] for r in res]):.3f}]")
        print(f"{mode:3s} {arr:5s} {scn:5s} B={B:3d}  "+"  ".join(row),flush=True)
