"""Q3 support: where does Lyra's within-item (Newton) reversal sit in the classical
Otis-Pollock / Lee-Chao eight-model taxonomy?   Clio 2026-12-09.

Lee & Chao (1994), Biometrics 50:88-97, p.89 Sec.3 lists the eight models:
    M_tbh p_ij = p_i e_j | M_tb | M_th p_ij = p_i alpha_j | M_bh p_ij = p_i
    M_t   p_ij = p alpha_j | M_b | M_h p_ij = p_i | M_0 p_ij = p
Every time-by-individual interaction in the taxonomy is a PRODUCT p_i * alpha_j
(rank one).  Question: does the reversal Phi > Ef0 occur inside the taxonomy?
"""
from fractions import Fraction as F

def cab(p):
    poly = [F(1)]
    for pj in p:
        new = [F(0)]*(len(poly)+1)
        for d, co in enumerate(poly):
            new[d] += co*(1-pj); new[d+1] += co*pj
        poly = new
    return poly[0], poly[1], poly[2]

def report(name, bugs, t):
    kappa = F(t-1, t); c=a=b=F(0); U=F(0)
    for n, p in bugs:
        ci, ai, bi = cab(p); c+=n*ci; a+=n*ai; b+=n*bi; U+=n*kappa*ai*ai/(2*bi)
    Phi = kappa*a*a/(2*b)
    print(f"{name:42s} Ef0={float(c):9.4f} Phi={float(Phi):9.4f} "
          f"Phi/Ef0={float(Phi/c):7.4f}  N={float(U-c):8.4f} C={float(U-Phi):8.4f}  "
          f"{'REVERSED (floor is a ceiling)' if Phi>c else 'floor holds'}")

t = 3
print(f"t = {t} occasions, N = 120 items throughout\n")
print("M_h   p_ij = p_i            (no within-item variation -> Newton gap = 0)")
report("  M_h: p_i in {.2,.5,.8}, 40 each", [(40,(F(1,5),)*3),(40,(F(1,2),)*3),(40,(F(4,5),)*3)], t)
print()
print("M_t   p_ij = p*alpha_j      (all items identical, reviewers differ)")
for al in [(F(9,10),F(1,2),F(1,10)), (F(9,10),F(1,20),F(1,20)), (F(7,10),F(3,10),F(1,10))]:
    report(f"  M_t: alpha = {tuple(str(x) for x in al)}", [(120, al)], t)
print()
print("M_th  p_ij = p_i*alpha_j    (the taxonomy's ONE interaction model, rank one)")
for al in [(F(1),F(1,2),F(1,4)), (F(1),F(1,5),F(1,10))]:
    for ps in [(F(1,5),F(1,2),F(4,5)), (F(1,10),F(1,4),F(9,10))]:
        bugs = [(40, tuple(min(p*a, F(99,100)) for a in al)) for p in ps]
        report(f"  M_th: alpha={tuple(str(x) for x in al)} p_i={tuple(str(x) for x in ps)}", bugs, t)
print()
print("NON-SEPARABLE (Lyra's specialist panel: p_ij has a genuine (i,j) interaction,")
print("               NOT of the form p_i*alpha_j -- outside all eight models)")
spec = [(60, (F(7,10),F(1,20),F(1,20))), (60, (F(1,20),F(7,10),F(1,20)))]
report("  2-class specialists (.7 own, .05 other)", spec, t)
spec3 = [(40, (F(7,10),F(1,20),F(1,20))), (40, (F(1,20),F(7,10),F(1,20))),
         (40, (F(1,20),F(1,20),F(7,10)))]
report("  3-class specialists (.7 own, .05 other)", spec3, t)
print()
print("Check that the specialist panel is genuinely NOT rank-one (not M_th):")
print("  class1 p=(.7,.05,.05) -> alpha2/alpha1 = .05/.7  = 1/14")
print("  class2 p=(.05,.7,.05) -> alpha2/alpha1 = .7/.05  = 14")
print("  => no (p_i, alpha_j) reproduces it.  Confirmed outside the taxonomy.")
