"""Q4, integer-multiplicity witness (so the two populations are honest bug counts, not
weights).  Clio 2026-12-09.  Search small integer populations at t=3 with EXACTLY equal
(Ef1, Ef2) and opposite sign of Phi - Ef0."""
from fractions import Fraction as F

t = 3; kappa = F(t-1, t)

def cab(p):
    poly = [F(1)]
    for pj in p:
        new = [F(0)]*(len(poly)+1)
        for d, co in enumerate(poly):
            new[d] += co*(1-pj); new[d+1] += co*pj
        poly = new
    return poly[0], poly[1], poly[2]

def pop(bugs):
    c = a = b = F(0)
    for n, p in bugs:
        ci, ai, bi = cab(p); c += n*ci; a += n*ai; b += n*bi
    Phi = kappa*a*a/(2*b)
    return c, a, b, Phi, Phi - c

# candidate bug types on a coarse rational grid
G = [F(k,10) for k in range(1,10)] + [F(k,20) for k in (1,3,19)]
HOM = [((p,)*t, cab((p,)*t)) for p in G]                      # Mh types (Newton gap 0)
SPEC = []
for p in G:
    for q in G:
        if q < p:
            SPEC.append(((p,q,q), cab((p,q,q))))
            SPEC.append(((p,p,q), cab((p,p,q))))

best = None
MAXN = 12
for pv, (cs, as_, bs) in SPEC:
    for nS in range(1, MAXN+1):
        tgt_a, tgt_b = nS*as_, nS*bs
        _, _, _, PhiS, dS = pop([(nS, pv)])
        if dS <= 0: continue                                   # need sign +
        for i,(p1,(c1,a1,b1)) in enumerate(HOM):
            for (p2,(c2,a2,b2)) in HOM[i+1:]:
                det = a1*b2 - a2*b1
                if det == 0: continue
                n1 = (tgt_a*b2 - tgt_b*a2)/det
                n2 = (tgt_b*a1 - tgt_a*b1)/det
                if n1 <= 0 or n2 <= 0: continue
                if n1.denominator != 1 or n2.denominator != 1: continue
                if n1 > 60 or n2 > 60: continue
                cA, aA, bA, PhiA, dA = pop([(n1,p1),(n2,p2)])
                if dA >= 0: continue                           # need sign -
                assert aA == tgt_a and bA == tgt_b and PhiA == PhiS
                tot = int(n1+n2+nS)
                score = (tot, abs(float(dA))+abs(float(dS)))
                if best is None or score < best[0]:
                    best = (score, p1, p2, int(n1), int(n2), pv, nS,
                            (cA,aA,bA,PhiA,dA), (cs*nS,tgt_a,tgt_b,PhiS,dS))

score, p1, p2, n1, n2, pv, nS, A, B = best
print("="*78)
print("Q4 WITNESS, integer bug counts, t = 3, exact rational arithmetic")
print("="*78)
print(f"Population A (model Mh: every bug reviewer-homogeneous, so Newton gap = 0)")
print(f"   {n1} bugs with p = ({p1[0]},{p1[0]},{p1[0]})")
print(f"   {n2} bugs with p = ({p2[0]},{p2[0]},{p2[0]})        total {n1+n2} bugs")
print(f"Population B (all bugs identical, reviewers heterogeneous, so CS gap = 0)")
print(f"   {nS} bugs with p = ({pv[0]},{pv[1]},{pv[2]})        total {nS} bugs")
print()
hdr = f"{'':16s} {'Ef1':>12s} {'Ef2':>12s} {'Phi':>12s} {'Ef0':>12s} {'Phi-Ef0':>12s}"
print(hdr); print('-'*len(hdr))
for lab, P in [("A (Mh)", A), ("B (specialist)", B)]:
    print(f"{lab:16s} {float(P[1]):12.6f} {float(P[2]):12.6f} {float(P[3]):12.6f} "
          f"{float(P[0]):12.6f} {float(P[4]):+12.6f}")
print()
print(f"  Ef1 exactly equal: {A[1] == B[1]}   = {A[1]} = {float(A[1]):.6f}")
print(f"  Ef2 exactly equal: {A[2] == B[2]}   = {A[2]} = {float(A[2]):.6f}")
print(f"  Phi exactly equal: {A[3] == B[3]}   = {A[3]} = {float(A[3]):.6f}")
print(f"  Phi - Ef0:  A = {float(A[4]):+.6f} (floor holds)   "
      f"B = {float(B[4]):+.6f} (floor VIOLATED)")
print()
print("  Identical (f1,f2) in expectation, identical corrected-Chao value Phi,")
print("  and Phi sits BELOW the truth in A and ABOVE it in B.")
print("  => (Ef1,Ef2) cannot sign Phi - Ef0 at t = 3.  Conjecture TRUE by witness.")
