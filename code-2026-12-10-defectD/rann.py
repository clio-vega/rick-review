"""REDUCTION TO H_N(0) ALONE.
Grassmannian 0-Hecke module U_i: basis eps_P, P in C([N],i), P != [i],
  pi_j eps_P = eps_{P\{j}+{j+1}} (j in P, j+1 notin P) | eps_P (j notin P, j+1 in P) | 0 (else)
P_0 = {1..i-2, i, i+2};  L_i := ann_H(eps_{P_0}) (left ideal);  H eps_{P_0} = span{eps_P : P>=P_0}.
CLAIM:  B_0^(i) = r.ann_H(L_i) = {h : L_i h = 0},  and dim = #{P>=P_0} = C(N,i)-N.
Also tests whether  dim L + dim r.ann(L) = N!  for RANDOM left ideals (Frobenius-type perp)."""
import sys, itertools
from collections import defaultdict
sys.path.insert(0,'/home/clio/projects/reviews/code-2026-12-09-h1eq')
from hecke import perms, length, rmul_s, des_right, dem_prod, dem_left
from reduce import rank_mod

def build(N):
    PN=perms(N); idx={w:k for k,w in enumerate(PN)}
    # Demazure product table pi_u * pi_v  (u on the left)
    prod={}
    for u in PN:
        for v in PN: prod[(u,v)]=dem_prod(u,v,N)
    return PN,idx,prod

def act(P,j,i):
    inP=j in P; inP1=(j+1) in P
    if inP and not inP1: return frozenset(P-{j}|{j+1})
    if (not inP) and inP1: return frozenset(P)
    return None

def orbit(N,i,P0):
    """P_0-orbit under the monoid, and the map v -> v.P_0 (None=HIGH)."""
    PN=perms(N)
    red={}
    def redword(w):
        word=[];x=list(w)
        while True:
            d=des_right(tuple(x),N)
            if not d: break
            k=min(d); word.append(k); x=list(rmul_s(tuple(x),k))
        return list(reversed(word))      # w = s_{red[0]} ... s_{red[-1]}
    out={}
    for v in PN:
        rw=redword(v); P=P0
        for k in reversed(rw):           # apply rightmost generator first
            if P is None: break
            P=act(P,k,i)
        out[v]=P
    return out

def rann_dim(N,PN,idx,prod,gens):
    """dim {h : g h = 0 for all g in gens}; gens are dicts v->coeff."""
    rows=[]
    for g in gens:
        acc=defaultdict(dict)
        for u,cu in g.items():
            for v in PN:
                t=prod[(u,v)]
                acc[t][idx[v]]=acc[t].get(idx[v],0)+cu
        for t,rr in acc.items():
            rr={c:x for c,x in rr.items() if x}
            if rr: rows.append(rr)
    return len(PN)-rank_mod(rows), rows

def run(N):
    PN,idx,prod=build(N)
    print(f"\n### N={N} ###")
    for i in range(2,N-1):
        P0=frozenset(list(range(1,i-1))+[i,i+2])
        orb=orbit(N,i,P0)
        reach=sorted(set(frozenset(P) for P in orb.values() if P is not None),key=sorted)
        ge=[P for P in itertools.combinations(range(1,N+1),i)
            if all(sorted(P)[k]>=sorted(P0)[k] for k in range(i))]
        # L_i generators
        byP=defaultdict(list)
        for v,P in orb.items(): byP[P].append(v)
        gens=[]
        for v in byP[None]: gens.append({v:1})
        for P,vs in byP.items():
            if P is None: continue
            for v in vs[1:]: gens.append({vs[0]:1, v:-1})
        dimL=len(PN)-len(reach)
        d,_=rann_dim(N,PN,idx,prod,gens)
        from math import comb
        print(f" i={i}: P_0={sorted(P0)}  |orbit|={len(reach)}  #{{P>=P_0}}={len(ge)}  "
              f"C(N,i)-N={comb(N,i)-N}  dim L_i={dimL}  dim r.ann(L_i)={d}   "
              f"PERP(dimL+drann==N!)={dimL+d==len(PN)}")
    # Frobenius-type test on random left ideals
    import random
    random.seed(11)
    print(" random left ideals: (dim L, dim r.ann, sum vs N!)")
    for trial in range(6):
        k=random.randint(1,3)
        seeds=[{random.choice(PN):1, random.choice(PN):random.choice([1,-1,2])} for _ in range(k)]
        # left ideal generated: span of pi_u * seed
        vecs=[]
        for s in seeds:
            for u in PN:
                acc=defaultdict(int)
                for v,c in s.items(): acc[prod[(u,v)]]+=c
                vecs.append({idx[t]:c for t,c in acc.items() if c})
        dimL=rank_mod(vecs)
        # r.ann of the ideal = r.ann of the generating set? no: need whole ideal, but
        # r.ann(L) = r.ann(generators) since L = sum H*gen and (h g) x = h (g x)
        d,_=rann_dim(N,PN,idx,prod,seeds)
        print(f"   trial{trial}: dimL={dimL} drann={d} sum={dimL+d} N!={len(PN)} "
              f"{'PERP' if dimL+d==len(PN) else 'NOT-PERP'}")

if __name__=='__main__':
    for N in eval(sys.argv[1]): run(N)
