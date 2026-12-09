"""Defect  B_0 = Hom_S(T/T_{>=r}, T)  vs  A_0 = ann_H(T_{>=r})/ann_H(T),
   built only over the weight blocks that host a low word (|D(x)|<r).
   Also reports the LAYER (|D(x)|) carrying each defect dimension."""
import sys, itertools, math
from collections import defaultdict
sys.path.insert(0,'/home/clio/projects/reviews/code-2026-11-14-q77')
from core import move, words_of_weight, asc, S_of, compositions
from hecke import perms, des_left, des_right, rmul_s
from reduce import rank_mod, Dset, pi_u_word

def defect(n,N,r,verbose=True):
    wts=list(compositions(N,n))
    blocks={mu:words_of_weight(mu) for mu in wts}
    low={}            # x -> mu
    for mu in wts:
        for x in blocks[mu]:
            if len(Dset(x))<r: low[x]=mu
    if not low: return 0,0,{}
    lowmus=sorted(set(low.values()))
    var={}
    for x in sorted(low):
        for t in blocks[low[x]]: var[(x,t)]=len(var)
    rows=[]
    for mu in lowmus:
        Smu=S_of(mu)
        v0=tuple(c for c,k in enumerate(mu,1) for _ in range(k))
        xs=[x for x in low if low[x]==mu]
        for nu in wts:
            for u in words_of_weight(nu):
                if not asc(u)<=Smu: continue
                phi={v0:u}; dq=[v0]
                while dq:
                    w=dq.pop()
                    for i in range(1,N):
                        w2=move(w,i); u2=move(phi[w],i)
                        if w2 in phi: assert phi[w2]==u2
                        else: phi[w2]=u2; dq.append(w2)
                for x in xs:
                    y=phi[x]; lowy=y in low
                    acc=defaultdict(dict)
                    for t in blocks[mu]:
                        s=phi[t]; acc[s][var[(x,t)]]=acc[s].get(var[(x,t)],0)+1
                    if lowy:
                        for s in blocks[nu]: acc[s][var[(y,s)]]=acc[s].get(var[(y,s)],0)-1
                    for s,rr in acc.items():
                        rr={c:v for c,v in rr.items() if v}
                        if rr: rows.append(rr)
    nv=len(var); dB0=nv-rank_mod(rows)
    layers=defaultdict(int)
    for x in low: layers[len(Dset(x))]+=1
    return dB0, nv, dict(layers)

def A0_dim(N,r):
    """dim ann_H(T>=r) - dim ann_H(T) assuming ann_H(K_J)=pibar_{w_J}H and the
       conjectural dim ann_H(T) = N! - sum_{l(lam)<=n}(f^lam)^2.  Returns the first part only."""
    PN=perms(N)
    return sum(1 for w in PN if len([i for i in range(1,N) if i not in des_left(w,N)])<r)

if __name__=='__main__':
    import sys
    for (n,N) in eval(sys.argv[1]):
        r=N-n
        dB0,nv,layers=defect(n,N,r)
        print(f"(n,N)=({n},{N}) r={r}: dim B_0={dB0} (vars {nv}) low-word layers (|D|:count)={layers}"
              f"  ann(T>=r) dim={A0_dim(N,r)}",flush=True)
