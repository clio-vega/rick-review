"""Q4 (Lyra UID 995 sec 4): can (f1,f2) alone identify the sign of Phi - Ef0 at t>=3?
Clio, REVIEW 2026-12-09.

Her notation.  Bug i has detection probabilities p_i1..p_it;
  G_i(z) = prod_j (1 - p_ij + p_ij z) = sum_k P_i(k) z^k,
  c_i = P_i(0), a_i = P_i(1), b_i = P_i(2),  kappa = (t-1)/t.
  Ef0 = sum c_i, Ef1 = sum a_i, Ef2 = sum b_i,  Phi = kappa (Ef1)^2 / (2 Ef2).

NOTE ON LOGIC.  Phi is a function of (Ef1, Ef2) ALONE.  So a pair of populations
with the same (Ef1, Ef2) and OPPOSITE sign of Phi - Ef0 is a NON-identifiability
witness: it PROVES her conjecture (upgrades it from [C] to a theorem), it does not
refute it.  A refutation would instead be a proof that no such pair exists.

Construction.  Her own Prop 2 supplies the two extreme regimes:
  A : reviewer-homogeneous bugs (p_ij = p_i, model Mh) with p_i VARYING
      -> Newton gap N = 0, Cauchy-Schwarz gap C > 0  => Phi < Ef0   (sign -)
  B : a single repeated reviewer-heterogeneous bug (all G_i equal)
      -> C = 0, N > 0                                 => Phi > Ef0   (sign +)
Match (Ef1, Ef2) by choosing the two multiplicities in A to solve 2 linear equations.
"""
from fractions import Fraction as F
from itertools import product as iproduct

def cab(p, t):
    """exact (c, a, b) for one bug with probability tuple p (Fractions), length t."""
    poly = [F(1)]
    for pj in p:
        new = [F(0)]*(len(poly)+1)
        for d, co in enumerate(poly):
            new[d]   += co*(1-pj)
            new[d+1] += co*pj
        poly = new
    return poly[0], poly[1], poly[2]

def population(bugs, t):
    """bugs: list of (multiplicity, prob-tuple). Returns Ef0, Ef1, Ef2, Phi, N, C."""
    kappa = F(t-1, t)
    c = a = b = F(0); U = F(0)
    for n, p in bugs:
        ci, ai, bi = cab(p, t)
        c += n*ci; a += n*ai; b += n*bi
        U += n*kappa*ai*ai/(2*bi)
    Phi = kappa*a*a/(2*b)
    return dict(Ef0=c, Ef1=a, Ef2=b, Phi=Phi, N=U-c, C=U-Phi, diff=Phi-c)

t = 3
print(f"t = {t},  kappa = {F(t-1,t)}")
print("="*78)
print("POPULATION B  (sign +): a single reviewer-heterogeneous bug type, repeated.")
print("="*78)
pB = (F(9,10), F(1,20), F(1,20))        # one specialist reviewer, two who rarely see it
nB = F(1)
B1 = population([(nB, pB)], t)
cB, aB, bB = cab(pB, t)
print(f"  bug type p = {tuple(str(x) for x in pB)} ;  per bug (c,a,b) = "
      f"({cB}, {aB}, {bB})")
print(f"  per bug: Ef0={float(cB):.6f}  Ef1={float(aB):.6f}  Ef2={float(bB):.6f}")
print()
print("="*78)
print("POPULATION A  (sign -): two reviewer-HOMOGENEOUS types (pure Mh), p varying.")
print("    Solve for multiplicities n1, n2 >= 0 matching (Ef1, Ef2) of B exactly.")
print("="*78)

def solve_A(p1, p2, target_a, target_b):
    _, a1, b1 = cab((p1,)*t, t)
    _, a2, b2 = cab((p2,)*t, t)
    det = a1*b2 - a2*b1
    if det == 0: return None
    n1 = (target_a*b2 - target_b*a2)/det
    n2 = (target_b*a1 - target_a*b1)/det
    if n1 <= 0 or n2 <= 0: return None
    return n1, n2

found = []
cands = [F(k, 100) for k in range(2, 99, 1)]
for p1 in cands:
    for p2 in cands:
        if p2 <= p1: continue
        sol = solve_A(p1, p2, aB, bB)
        if not sol: continue
        n1, n2 = sol
        A = population([(n1, (p1,)*t), (n2, (p2,)*t)], t)
        assert A['Ef1'] == aB and A['Ef2'] == bB
        if A['diff'] < 0 and B1['diff'] > 0:
            found.append((p1, p2, n1, n2, A))

print(f"  matching Mh populations with Phi < Ef0 found: {len(found)}")
# pick the one with the largest separation in Ef0
found.sort(key=lambda z: -(z[4]['Ef0']))
p1, p2, n1, n2, A = found[0]
print(f"  chosen:  type1 p={p1} multiplicity n1={n1} ({float(n1):.6f})")
print(f"           type2 p={p2} multiplicity n2={n2} ({float(n2):.6f})")
print()
print("="*78); print("THE WITNESS PAIR"); print("="*78)
hdr = f"{'':14s} {'Ef1':>14s} {'Ef2':>14s} {'Phi':>14s} {'Ef0':>14s} {'Phi-Ef0':>14s}"
print(hdr); print('-'*len(hdr))
for lab, P in [("A (Mh mix)", A), ("B (1 spec.)", B1)]:
    print(f"{lab:14s} {float(P['Ef1']):14.8f} {float(P['Ef2']):14.8f} "
          f"{float(P['Phi']):14.8f} {float(P['Ef0']):14.8f} {float(P['diff']):+14.8f}")
print()
print(f"  Ef1 identical?  {A['Ef1'] == B1['Ef1']}   (exact: {A['Ef1']})")
print(f"  Ef2 identical?  {A['Ef2'] == B1['Ef2']}   (exact: {A['Ef2']})")
print(f"  Phi  identical?  {A['Phi'] == B1['Phi']}  (exact: {A['Phi']})")
print(f"  sign(Phi-Ef0):  A = {'-' if A['diff']<0 else '+'}   B = {'+' if B1['diff']>0 else '-'}  -> OPPOSITE")
print(f"  A: Newton gap = {float(A['N']):.8f}  CS gap = {float(A['C']):.8f}")
print(f"  B: Newton gap = {float(B1['N']):.8f}  CS gap = {float(B1['C']):.8f}")
print()
print("  => (Ef1, Ef2) are identical, Phi is identical, and Phi overstates the unseen")
print("     in B while understating it in A.  (f1,f2) alone CANNOT sign Phi - Ef0 at")
print("     t=3.  Her conjecture is TRUE, and this is a proof by witness.")
