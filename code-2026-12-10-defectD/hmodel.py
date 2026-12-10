"""Pure H_N(0) / Grassmannian model.  r=2, layer {i}.
  x_0^(i) = (1,..,i,i-1,i,..,n)  <->  g_0 with Des_R(g_0)={i}, Des_L(g_0)={i-1,i+1}
  P_0 = g_0([i]) = {1,..,i-2, i, i+2}
  CLAIMS tested:
   (C1) left 0-Hecke action on Grassmannian subsets:
        s_j . P = P\{j}u{j+1} if j in P, j+1 notin P ; P if j notin P, j+1 in P ; HIGH otherwise
   (C2) A_0^(i) = pi_{g_0} pibar_{c_i} H ,  c_i = w_{[N-1]\{i}}, and pi_{g_0} pibar_{c_j}=0 for j!=i
   (C3) dim A_0^(i) = binom(N,i) - N = #{P >= P_0 in Gale order}
   (C4) which pibar_{w_R} survive: pi_{g_0} pibar_{w_R} != 0  <->  ?
"""
import sys, itertools
from collections import defaultdict
sys.path.insert(0,'/home/clio/projects/reviews/code-2026-12-09-h1eq')
from hecke import (perms, length, rmul_s, lmul_s, dem_left, dem_right,
                   des_left, des_right, dem_prod, longest_parabolic)
from reduce import rank_mod

def gras(N,i,P):
    """the Grassmannian permutation g with g([i]) = P (sorted incr), g incr on [i+1,N]."""
    P=sorted(P); Q=sorted(set(range(1,N+1))-set(P))
    return tuple(P+Q)

def g0_of(N,i):
    P0=list(range(1,i-1))+[i,i+2]
    return gras(N,i,P0), frozenset(P0)

def act_subset(N,P,j):
    """C1 rule."""
    inP=j in P; inP1=(j+1) in P
    if inP and not inP1: return frozenset(P-{j}|{j+1})
    if (not inP) and inP1: return frozenset(P)
    return None            # HIGH

def check_C1(N):
    bad=0
    for i in range(1,N):
        for P in itertools.combinations(range(1,N+1),i):
            P=frozenset(P); g=gras(N,i,P)
            for j in range(1,N):
                h=dem_left(g,j)
                dr=des_right(h,N)
                pred=act_subset(N,P,j)
                if pred is None:
                    ok = len(dr)>=2
                else:
                    ok = (dr<= {i}) and frozenset(gras(N,i,pred))==frozenset(h) and h==gras(N,i,pred)
                if not ok: bad+=1; print("  C1 FAIL",i,sorted(P),j,h,sorted(dr),pred and sorted(pred))
    print(f"  C1 (N={N}): {'OK' if bad==0 else f'{bad} failures'}")

def gale_ge(P,P0,i):
    a=sorted(P); b=sorted(P0)
    return all(a[k]>=b[k] for k in range(i))

def run(N):
    print(f"\n### N={N} (n=N-2={N-2}) ###")
    check_C1(N)
    PN=perms(N)
    pibar_basis={}      # pibar_w expanded in pi basis:  pibar_w = sum mu(v,w) pi_v
    # build pibar_w recursively: pibar_e=pi_e ; pibar_{w} for w=w' s_i with i in Des_R(w):
    # pibar_w = pibar_{w'} * pibar_i = pibar_{w'} - pibar_{w'} pi_i
    def pi_times_pi(vec,j):
        out=defaultdict(int)
        for v,c in vec.items(): out[dem_right(v,j)]+=c
        return {v:c for v,c in out.items() if c}
    def pibar_of(w):
        if w in pibar_basis: return pibar_basis[w]
        if length(w)==0: res={tuple(range(1,N+1)):1}
        else:
            j=min(des_right(w,N)); wp=rmul_s(w,j)
            a=pibar_of(wp); b=pi_times_pi(a,j)
            res=defaultdict(int)
            for v,c in a.items(): res[v]+=c
            for v,c in b.items(): res[v]-=c
            res={v:c for v,c in res.items() if c}
        pibar_basis[w]=res; return res
    def lmul_pi(g,vec):      # pi_g * vec
        out=defaultdict(int)
        for v,c in vec.items(): out[dem_prod(g,v,N)]+=c
        return {v:c for v,c in out.items() if c}

    for i in range(2,N-1):
        g0,P0=g0_of(N,i)
        assert des_right(g0,N)=={i}, (g0,des_right(g0,N))
        assert des_left(g0,N)=={i-1,i+1}, (g0,des_left(g0,N))
        nge=sum(1 for P in itertools.combinations(range(1,N+1),i) if gale_ge(P,P0,i))
        # C2: pi_{g0} pibar_{c_j} for all j
        nz=[]
        for j in range(1,N):
            cj=longest_parabolic(set(range(1,N))-{j},N)
            val=lmul_pi(g0,pibar_of(cj))
            if val: nz.append(j)
        # C3/C4 : image pi_{g0} pibar_{c_i} H  spanned by pi_{g0} pibar_{w_R}, R i-subset
        ci=longest_parabolic(set(range(1,N))-{i},N)
        Rbasis=[w for w in PN if des_left(w,N)>=set(range(1,N))-{i}]
        assert len(Rbasis)==len(list(itertools.combinations(range(1,N+1),i)))
        rows=[]; surv=[]
        allv={v:k for k,v in enumerate(PN)}
        for w in Rbasis:
            val=lmul_pi(g0,pibar_of(w))
            if val: surv.append(w)
            rows.append({allv[v]:c for v,c in val.items()})
        dim=rank_mod([r for r in rows if r])
        print(f"  i={i}: P_0={sorted(P0)}  #{{P>=P_0}}={nge}  C(N,i)-N={len(list(itertools.combinations(range(1,N+1),i)))-N}"
              f"  |nonzero pi_g0 pibar_cj|: j in {nz} (want [{i}])"
              f"  dim A_0^(i)=dim pi_g0 pibar_ci H = {dim}   #surviving pibar_wR = {len(surv)}")
        # which R survive?
        Rs=sorted(tuple(sorted(set(w.index(k)+1 for k in range(1,i+1)))) for w in surv) if surv else []
        if N<=6:
            # R <-> the i-subset: w^{-1} decreasing on [1,i] and [i+1,N]; R = w([1..i])? report both
            RA=sorted(tuple(sorted(w[:i])) for w in surv)
            print(f"      surviving R (= w([1..i])): {RA}")
            print(f"      Gale->=P_0 subsets        : {sorted(P for P in itertools.combinations(range(1,N+1),i) if gale_ge(P,P0,i))}")

if __name__=='__main__':
    for N in eval(sys.argv[1]): run(N)
