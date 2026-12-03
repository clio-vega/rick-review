"""REVIEW 2026-12-03 c2, Item 2: does a single 'D-budget' (paired marginals differ by <= D) collapse the caveats?
(i) Edge-drift reading: every cycle edge |p(s)-p(s+1)| <= D (both judges). Max first-order per-item mean
    (1/k) max sum_s x_s (y_s - y_{s+1}) by alternating LP (exact LP in each block; random restarts).
    Compare with the range reading (range over the cycle <= D): (1/k) * D^2 floor(k/2) (11-30 c2, exact).
(ii) Independence: D = 0 (all marginals 1/2) but cross-item dependence W_j^t = 1 - W_i^s.
"""
import itertools
from fractions import Fraction as Fr
import numpy as np

def best_x(u, D, m=4):
    # maximise sum x_s u_s s.t. |x_s - x_{s+1}| <= D (cyclic), x_s in [0,1], x_s on grid (D/m)Z.
    # Exact DP on the grid (cycle: fix x_0, close the loop). Gives a LOWER bound on the LP optimum.
    k = len(u); h = D / m; G = np.arange(0, 1 + 1e-12, h); n = len(G)
    best, bx = -np.inf, None
    for i0 in range(n):
        val = np.full(n, -np.inf); val[i0] = G[i0] * u[0]; arg = []
        for s in range(1, k):
            nv = np.full(n, -np.inf); a = np.zeros(n, dtype=int)
            for j in range(n):
                lo, hi = max(0, j - m), min(n, j + m + 1)
                p = lo + int(np.argmax(val[lo:hi])); nv[j] = val[p] + G[j] * u[s]; a[j] = p
            val = nv; arg.append(a)
        lo, hi = max(0, i0 - m), min(n, i0 + m + 1)
        j = lo + int(np.argmax(val[lo:hi]))
        if val[j] > best:
            best = val[j]; idx = [j]
            for a in reversed(arg): idx.append(a[idx[-1]])
            bx = G[np.array(idx[::-1])]
    return bx, best

def best_y(x, D):
    # sum_s x_s (y_s - y_{s+1}) = sum_s y_s (x_s - x_{s-1}); maximise over y with same constraints
    k = len(x); c = np.array([x[s] - x[s - 1] for s in range(k)])
    return best_x(c, D)

rng = np.random.default_rng(1)
D = 0.05
print(f"D = {D}:  edge-drift reading vs range reading (per-item first-order mean, units D^2)")
for k in [2, 3, 4, 6, 8, 12, 16]:
    best = 0
    for _ in range(4):
        y = rng.random(k)
        for _ in range(8):
            x, _v = best_y(y, D)
            k_ = k
            u = [y[s] - y[(s + 1) % k] for s in range(k)]
            x, _v = best_x(u, D)
            y, v = best_y(x, D)
        best = max(best, v)
    print(f"  k={k:2d}: edge-drift max/k = {best/k/D**2:7.3f} D^2   range reading = {(k//2)/k:5.3f} D^2"
          f"   (k^2/8/k = {k/8:5.3f})")

print("\n(ii) D = 0, cross-item dependence: W_i^s, W_j^s, W_i^t iid Bern(1/2), W_j^t = 1 - W_i^s")
E = Fr(0)
for a, b, c in itertools.product([0, 1], repeat=3):  # a=W_i^s, b=W_j^s, c=W_i^t
    d = 1 - a
    E += Fr(1, 8) * ((a * b - a * d) + (c * d - c * b))
print("  same-item independence holds for s and for t; all marginals 1/2 (D=0)")
print("  E[pair sum (U_s-V_s)+(U_t-V_t)] =", E, " > 2*delta = 0  => pair factor has mean 1 + lam*", E)
# simulate the disjoint-pair e-process under this null
R, P, lam = 2000, 500, 0.5
rej = 0
for r in range(R):
    a = rng.integers(0, 2, P); b = rng.integers(0, 2, P); c = rng.integers(0, 2, P); d = 1 - a
    Y = (a - c) * (b - d)
    if (np.cumsum(np.log1p(lam * Y))).max() >= np.log(20): rej += 1
print(f"  disjoint-pair e-process, delta=0, lam={lam}, {P} pairs, R={R}: Type-I = {rej/R:.3f}")
