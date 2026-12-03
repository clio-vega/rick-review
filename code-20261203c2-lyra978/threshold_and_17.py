"""REVIEW 2026-12-03 c2. (a) Two-sided check that Lyra's corner-grid delta_min equals
delta* = 4 eps^2 floor(k/2)/k (the lambda->0 threshold of the per-item cyclic product at cycle completion).
(b) Locate the 17/200 counterexample: is it inside H_eps? per-item vs pair vs cycle product.
Reuses cyc_exact_1130c2.run (my 11-30 c2 brute force: all 2^{2k} outcomes x all 2^{2k} corners)."""
from fractions import Fraction as Fr
from cyc_exact_1130c2 import run

lams = [1e-4, 1e-3, 1e-2, 0.05, 0.1, 0.25, 0.5, 0.75, 1.0]
grid = [0.15, 0.3, 0.5, 0.7, 0.85]
centres = [(a, b) for a in grid for b in grid]
print("(a) delta = c * delta*,  delta* = 4 eps^2 floor(k/2)/k")
for k in range(2, 7):
    ds = 4 * (k // 2) / k
    for eps in [0.05, 0.1]:
        row = []
        for c in [1.0, 0.98]:
            (w, info), _ = run(k, eps, lambda e, kk, c=c: c * ds * e * e, lams, centres)
            row.append(f"c={c}: max(E-1)={w:+.3e} at lam={info[2]:.2e}")
        print(f"k={k} eps={eps} delta*/eps^2={ds:.4f}  " + " | ".join(row))

print("\n(b) 17/200 configuration, eps = 1/20, delta = 2 eps^2 = 1/200")
eps = Fr(1, 20); delta = 2 * eps**2
pi_s, pj_s, pj_t = Fr(9, 10), Fr(55, 100), Fr(45, 100)
per_item = pi_s * (pj_s - pj_t) - delta
print(" per-item mean E[U_s-V_s]-delta =", per_item, "(=17/200:", per_item == Fr(17, 200), ")")
print(" H_eps on j: |pj(s)-pj(t)| =", abs(pj_s - pj_t), "<= 2eps =", 2 * eps, ":", abs(pj_s - pj_t) <= 2 * eps)
for pi_t in [Fr(8, 10), Fr(9, 10), Fr(1)]:
    pair = (pi_s - pi_t) * (pj_s - pj_t) - 2 * delta  # pair sum of the two per-item means minus 2delta
    print(f"  pi(t)={pi_t}: |pi(s)-pi(t)|={abs(pi_s-pi_t)} (H_eps ok: {abs(pi_s-pi_t) <= 2*eps});"
          f"  item t mean = {pi_t*(pj_t-pj_s)-delta};  pair mean - 2delta = {pair}")
# exact cycle (k=2) product at completion, lam = 1/(1+2delta) cap (pair cap), with 0.9 and pi(t) = 1 - tiny? use 0.8 worst
import itertools
def Eprod(p_i, p_j, lam):
    k = len(p_i); E = Fr(0)
    for W in itertools.product([0, 1], repeat=2 * k):
        Wi, Wj = W[:k], W[k:]
        pr = Fr(1)
        for s in range(k):
            pr *= p_i[s] if Wi[s] else 1 - p_i[s]
            pr *= p_j[s] if Wj[s] else 1 - p_j[s]
        f = Fr(1)
        for s in range(k):
            f *= 1 + lam * (Wi[s] * (Wj[s] - Wj[(s + 1) % k]) - delta)
        E += pr * f
    return E
for pi_t in [Fr(8, 10), Fr(9, 10), Fr(1)]:
    for lam in [Fr(1, 100), Fr(1, 2), 1 / (1 + 2 * delta)]:
        E = Eprod([pi_s, pi_t], [pj_s, pj_t], lam)
        print(f"  k=2 cycle product, pi=(9/10,{pi_t}), pj=(11/20,9/20), lam={lam}: E-1 = {E-1} ({float(E-1):+.3e})")
