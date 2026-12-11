"""Checks 2-6 for the Rick review, 2026-12-11. Independent of Rick's code."""
import json, itertools
from math import comb
from conj_test import (partitions, syt, descents, comp_to_desset, compositions, d_table)

# ---------- (ii) Norton = descent-pair count = sum_lambda d d  (brute force over S_N)
def Des(w):   # w as tuple, 1-based values
    return frozenset(i for i in range(1, len(w)) if w[i-1] > w[i])
def inv(w):
    out=[0]*len(w)
    for i,x in enumerate(w): out[x-1]=i+1
    return tuple(out)

print("=== (ii) Norton N_ab = #{sigma: Des=D(b), Des(inv)=D(a)} vs sum_lambda d(a,l)d(b,l) ===")
for N in (3,4,5):
    d = d_table(N); lams=list(partitions(N)); comps=list(compositions(N))
    Ds=[comp_to_desset(c) for c in comps]
    bad=0
    cnt={}
    for w in itertools.permutations(range(1,N+1)):
        cnt[(Des(inv(w)),Des(w))] = cnt.get((Des(inv(w)),Des(w)),0)+1
    for i,Da in enumerate(Ds):
        for j,Db in enumerate(Ds):
            rsk = sum(d.get((Da,l),0)*d.get((Db,l),0) for l in lams)
            if cnt.get((Da,Db),0) != rsk: bad+=1
    print(f"  N={N}: mismatches {bad}/{len(comps)**2}")

# ---------- (iii) m^T C^A m  vs  dim S_0(n,N) = C(n^2+N-1, N)
print("\n=== (iii) m^T C^A m  vs  dim S_0(n,N)=C(n^2+N-1,N)  vs  dim A (=dim B where DC holds) ===")
data=json.load(open('/tmp/rick-wip/proofs/wake308/cartan_results.json'))
print(f"{'pair':>7} {'m_alpha':>18} {'mCm':>7} {'C(n^2+N-1,N)':>13} {'dim A':>6}")
for e in data:
    n,N,C,al = e['n'],e['N'],e['cartan'],e['alphas']
    m=[comb(n+len(a)-1,N) for a in al]
    mCm=sum(m[i]*m[j]*C[i][j] for i in range(len(m)) for j in range(len(m)))
    print(f"({n},{N}) {str(m):>18} {mCm:>7} {comb(n*n+N-1,N):>13} {e['dim_A']:>6}")

# ---------- (iv) evacuation descent property, and d(alpha^r, lambda) = d(alpha, lambda)
print("\n=== (iv) reversal-invariance d(alpha^r,lambda)=d(alpha,lambda) ===")
for N in (3,4,5,6):
    d=d_table(N); bad=0; tot=0
    for lam in partitions(N):
        for c in compositions(N):
            cr=tuple(reversed(c)); tot+=1
            if d.get((comp_to_desset(c),lam),0)!=d.get((comp_to_desset(cr),lam),0): bad+=1
    print(f"  N={N}: mismatches {bad}/{tot}")
print("  (note: D(alpha^r) = {N-i : i in D(alpha)} -- check:")
for c in [(2,1,1),(1,3,2),(2,2)]:
    N=sum(c); Dc=comp_to_desset(c); Dr=comp_to_desset(tuple(reversed(c)))
    print(f"    alpha={c}: D={sorted(Dc)}  D(alpha^r)={sorted(Dr)}  {{N-i}}={sorted(N-i for i in Dc)}")

# ---------- (v) the hidden transposition: sum over LIVE alpha of d(alpha,lambda)
print("\n=== (v) why sum of (lam1<=n) form over live alphas = sum_{ell<=n}(f^lam)^2 (my Remark 8) ===")
def flam(lam): return len(syt(lam))
for e in data:
    n,N,al=e['n'],e['N'],e['alphas']; d=d_table(N)
    Ds=[comp_to_desset(tuple(a)) for a in al]
    lhs=sum((sum(d.get((D,l),0) for D in Ds))**2 for l in partitions(N) if l[0]<=n)
    rhs=sum(flam(l)**2 for l in partitions(N) if len(l)<=n)
    # is sum_{alpha live} d(alpha,lambda) = f^{lambda'} for lambda_1<=n ?
    perlam=[]
    for l in partitions(N):
        if l[0]<=n:
            s=sum(d.get((D,l),0) for D in Ds)
            lt=tuple(sorted((sum(1 for x in l if x>i) for i in range(l[0])),reverse=True))
            perlam.append((l,s,flam(lt)))
    ok=all(s==ft for _,s,ft in perlam)
    print(f"  ({n},{N}): sum={lhs}  Rem8={rhs}  match={lhs==rhs}   "
          f"[sum_live d(.,lam)=f^(lam') for all lam_1<=n: {ok}]")

# ---------- (vi) the two (2c) spot-checks
print("\n=== (vi) spot-checks of the followup's worked examples ===")
d4=d_table(4); d5=d_table(5)
a=comp_to_desset((2,2))
print(f"  (2,4) alpha=beta=(2,2): D(alpha)={sorted(a)}")
for l in partitions(4):
    print(f"    lambda={l} (lam1={l[0]}, ell={len(l)}): d={d4.get((a,l),0)}")
print(f"    d((2,2),(2,2)) [shape (2,2)] = {d4.get((a,(2,2)),0)}   (followup says 0)")
print(f"    N^(2)_(2,2),(2,2) = sum_{{ell<=2}} d^2 = {sum(d4.get((a,l),0)**2 for l in partitions(4) if len(l)<=2)}   (followup says 1)")
print(f"    full Norton      = sum_{{all l}} d^2 = {sum(d4.get((a,l),0)**2 for l in partitions(4))}")
print(f"    lam1<=2 form     = {sum(d4.get((a,l),0)**2 for l in partitions(4) if l[0]<=2)}  (true C^A=1 from his JSON)")
b=comp_to_desset((2,2,1))
print(f"  (2,5) alpha=beta=(2,2,1): D(alpha)={sorted(b)}")
print(f"    full Norton = {sum(d5.get((b,l),0)**2 for l in partitions(5))}   (followup says 2)")
print(f"    lam1<=2     = {sum(d5.get((b,l),0)**2 for l in partitions(5) if l[0]<=2)}")
print(f"    ell<=2      = {sum(d5.get((b,l),0)**2 for l in partitions(5) if len(l)<=2)}")
