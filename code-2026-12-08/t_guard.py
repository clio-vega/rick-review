"""Is the '0 < c' guard a defect of our integer-coordinate statement, or an N-encoding artifact?
Shifted diagram of strict kappa: boxes (i,j) with 0<=i<len(kappa), i<=j<i+kappa[i]  (0-based).
Up-set (order filter) U wrt the component-wise order restricted to the diagram.
Claim under review: (c,c) in U is NON-MINIMAL in U  iff  c>0 and (c-1,c) in U.
"""
from itertools import combinations
def diagram(kap):
    return [(i,j) for i in range(len(kap)) for j in range(i,i+kap[i])]
def leq(a,b): return a[0]<=b[0] and a[1]<=b[1]
def upsets(D):
    """all order filters of the induced poset (brute force over subsets for small D)"""
    n=len(D); out=[]
    for mask in range(1<<n):
        S={D[k] for k in range(n) if mask>>k&1}
        if all(not(leq(s,d) and d not in S) for s in S for d in D): out.append(S)
    return out
def strict_parts(maxn=5):
    res=[]
    for r in range(1,4):
        for c in combinations(range(1,maxn+1),r):
            res.append(tuple(sorted(c,reverse=True)))
    return res
badZ=badN=tot=0
for kap in strict_parts(5):
    D=diagram(kap)
    if len(D)>14: continue
    for U in upsets(D):
        for c in range(len(kap)):
            box=(c,c)
            if box not in U: continue
            tot+=1
            nonmin = any(leq(d,box) and d!=box for d in U)
            # INTEGER coordinates: predecessor (c-1,c), exists in D only if c>=1
            predZ = (c-1,c)
            claimZ = (c>0 and predZ in U)
            # NAT coordinates with truncated subtraction: c-1 saturates to 0
            predN = (max(c-1,0), c)
            claimN_unguarded = (predN in U)
            if nonmin != claimZ: badZ+=1
            if nonmin != claimN_unguarded: badN+=1
print(f"diagonal boxes tested over all up-sets of all small shifted diagrams: {tot}")
print(f"  integer-coordinate claim  '(c>0) and (c-1,c) in U'   : {badZ} failures")
print(f"  Nat truncated-subtraction, guard REMOVED             : {badN} failures")
print()
print("Is the guard REDUNDANT over Z (i.e. implied, not an added hypothesis)?")
# over Z, is 'c>0' implied by '(c-1,c) in U' ?  (c-1,c) with c=0 is (-1,0), never in D.
D_all=set()
for kap in strict_parts(5): D_all|=set(diagram(kap))
print("  does any diagram contain a box with first coordinate -1? ", any(b[0]<0 for b in D_all))
print("  => over Z, '(c-1,c) in U' already forces c>0; the guard is implied, not extra.")
