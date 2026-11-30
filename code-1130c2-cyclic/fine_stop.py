"""Per-pair factor 1+lam*Y, Y=(Wis-Wit)(Wjs-Wjt)-2delta, items s then t, null = independence.
(1) Coarse filtration: E[1+lam*Y] <= 1.  (2) Item-level stopping time tau: after item s, continue only if the
conditional mean of Y is positive, else stop (wealth stays 1). Is E[M_tau] <= 1?  Exact Fractions."""
from fractions import Fraction as F
import itertools
def run(pis, pjs, pit, pjt, delta, lam):
    P = lambda p, w: p if w else 1 - p
    full = F(0); stop = F(0)
    for a, b in itertools.product([0, 1], repeat=2):          # item s outcome
        ps = P(pis, a) * P(pjs, b)
        condY = sum(P(pit, c) * P(pjt, d) * ((a - c) * (b - d) - 2 * delta) for c, d in itertools.product([0, 1], repeat=2))
        full += ps * (1 + lam * condY)
        stop += ps * (1 + lam * condY if condY > 0 else 1)
    return full, stop
eps = F(1, 20); delta = 2 * eps * eps; lam = 1 / (1 + 2 * delta)
for p in [(F(1,2),)*4, (F(9,10), F(11,20), F(17,20), F(9,20))]:
    full, stop = run(*p, delta, lam)
    print("marginals", [str(x) for x in p], " E[M at completion] =", full, float(full), "  E[M_tau item-level] =", stop, float(stop))
