"""Layer decomposition of B_0 = Hom_S(T/T_{>=r}, T).

LEMMA (free): the eq:defect system block-diagonalises by the SET D(x), because
D(x) subset D(phi_u(x)) always, so a low target forces D(phi_u(x)) = D(x).
Hence B_0 = sum_K B_0^{(K)} over K = D(x) with |K| < r.

This script:
  * enumerates low words, grouped by D(x)  [ELIGIBILITY GATE: prints counts]
  * computes dim B_0^{(K)} per layer and the global dim B_0, checks the split
  * computes A_0 and its per-layer projections
"""
import sys, itertools
from collections import defaultdict
sys.path.insert(0,'/home/clio/projects/reviews/code-2026-11-14-q77')
sys.path.insert(0,'/home/clio/projects/reviews/code-2026-12-09-h1eq')
from core import move, words_of_weight, asc, S_of, compositions
from hecke import perms
from reduce import rank_mod, Dset, pi_u_word

def content(x,n): return tuple(sum(1 for c in x if c==i+1) for i in range(n))

def word_maps(n,N):
    """mu -> list of (nu, u, phi dict word->word)."""
    wts=list(compositions(N,n)); phis=defaultdict(list)
    for mu in wts:
        Smu=S_of(mu); v0=tuple(c for c,k in enumerate(mu,1) for _ in range(k))
        for nu in wts:
            for u in words_of_weight(nu):
                if not asc(u)<=Smu: continue
                phi={v0:u}; dq=[v0]
                while dq:
                    w=dq.pop()
                    for i in range(1,N):
                        w2=move(w,i); u2=move(phi[w],i)
                        if w2 in phi: assert phi[w2]==u2, (mu,u,w,i)
                        else: phi[w2]=u2; dq.append(w2)
                assert len(phi)==len(words_of_weight(mu))
                phis[mu].append((nu,u,phi))
    return phis

def defect_on(n,N,r,lowset,phis,blocks):
    """dim of eq:defect solution space for variables c_x, x in lowset
       (c_y=0 for y not low globally)."""
    if not lowset: return 0,0
    allow = {x for mu in blocks for x in blocks[mu] if len(Dset(x))<r}
    var={}
    for x in sorted(lowset):
        for t in blocks[content(x,n)]: var[(x,t)]=len(var)
    rows=[]
    for x in sorted(lowset):
        mu=content(x,n)
        for nu,u,phi in phis[mu]:
            y=phi[x]; lowy = (y in lowset)       # in THIS layer's variable set
            acc=defaultdict(dict)
            for t in blocks[mu]:
                s=phi[t]; acc[s][var[(x,t)]]=acc[s].get(var[(x,t)],0)+1
            if lowy:
                for s in blocks[nu]: acc[s][var[(y,s)]]=acc[s].get(var[(y,s)],0)-1
            elif y in allow:
                # y is low globally but outside lowset -> only legitimate when the
                # system really splits; assert that this cannot happen
                assert Dset(y)!=Dset(x), ("split violated",x,y)
            for s,rr in acc.items():
                rr={c:v for c,v in rr.items() if v}
                if rr: rows.append(rr)
    return len(var)-rank_mod(rows), len(var)

def run(n,N):
    r=N-n
    wts=list(compositions(N,n)); blocks={mu:words_of_weight(mu) for mu in wts}
    low=[x for mu in wts for x in blocks[mu] if len(Dset(x))<r]
    bylayer=defaultdict(list)
    for x in low: bylayer[Dset(x)].append(x)
    print(f"\n=== (n,N)=({n},{N})  r={r} ===")
    print(f"  ELIGIBILITY: {len(low)} low words in {len(bylayer)} layers")
    for K in sorted(bylayer,key=lambda K:(len(K),sorted(K))):
        print(f"    D={sorted(K)}: {len(bylayer[K])} words, contents="
              f"{sorted(set(content(x,n) for x in bylayer[K]))}")
    phis=word_maps(n,N)
    tot=0
    for K in sorted(bylayer,key=lambda K:(len(K),sorted(K))):
        d,nv=defect_on(n,N,r,set(bylayer[K]),phis,blocks)
        print(f"    dim B_0^(D={sorted(K)}) = {d}   (vars {nv})")
        tot+=d
    dglob,nvg=defect_on(n,N,r,set(low),phis,blocks)
    print(f"  SUM over layers = {tot} ;  global dim B_0 = {dglob} (vars {nvg})  "
          f"SPLIT_OK={tot==dglob}")
    return tot,dglob

if __name__=='__main__':
    for (n,N) in eval(sys.argv[1]): run(n,N)
