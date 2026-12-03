"""Independent Method A (fixed-null Type-I) — Clio, REVIEW 2026-12-03 c2.
Written from the paper's description, imports nothing of Lyra's. Different RNG stream
(seeded per run with SeedSequence), different code path (explicit cell loops, log-wealth).
Usage: python3 methodA_indep.py [R] [N]
"""
import sys
import numpy as np

R = int(sys.argv[1]) if len(sys.argv) > 1 else 500
N = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
Q, BLOCK, THRESH = 5, 20, 20.0
LAM_FIXED = 0.5
LAM_GRID = np.arange(1, 10) / 10.0


def probs(theta):
    return (np.clip(0.30 + 0.5 * (theta - 0.5), 0.02, 0.98),
            np.clip(0.35 + 0.5 * (theta - 0.5), 0.02, 0.98))


def partner(stratum, n):
    """cyclic partner within each (block, stratum) cell; -1 = no bet"""
    t = -np.ones(n, dtype=int)
    for b0 in range(0, n, BLOCK):
        for k in range(Q):
            cell = [s for s in range(b0, min(b0 + BLOCK, n)) if stratum[s] == k]
            if len(cell) >= 2:
                for j, s in enumerate(cell):
                    t[s] = cell[(j + 1) % len(cell)]
    return t


def max_wealth(X, lam):
    """X: increments U-V-delta on betting items; lam scalar or per-item array"""
    logW = np.cumsum(np.log1p(lam * X))
    return np.exp(logW)


def one_run(rng, slack):
    theta = rng.random(N)
    pi, pj = probs(theta)
    Wi = (rng.random(N) < pi).astype(float)
    Wj = (rng.random(N) < pj).astype(float)
    k = np.minimum((theta * Q).astype(int), Q - 1)
    eps = np.zeros(Q)
    for q in range(Q):
        m = k == q
        eps[q] = max(np.ptp(pi[m]), np.ptp(pj[m])) / 2 if m.any() else 0.0
    e = eps[k]
    delta = {'quad': 2 * e**2, 'lin': 2 * e, 'zero': 0 * e}[slack]
    t = partner(k, N)
    bet = t >= 0
    X = np.where(bet, Wi * Wj - Wi * Wj[np.where(bet, t, 0)] - delta, 0.0)
    lam_cap = 1.0 / (1.0 + delta)
    Mf = max_wealth(X, np.minimum(LAM_FIXED, lam_cap))
    Mm = np.mean([max_wealth(X, np.minimum(l, lam_cap)) for l in LAM_GRID], axis=0)
    return Mf.max(), Mm.max()


def main():
    ss = np.random.SeedSequence(20261203)
    kids = ss.spawn(R)
    for slack in ['quad', 'lin', 'zero']:
        mf, mm = np.array([one_run(np.random.default_rng(c), slack) for c in kids]).T
        print(f"slack={slack:5s} R={R} N={N}  TypeI fixed={np.mean(mf >= THRESH):.3f} "
              f"mix={np.mean(mm >= THRESH):.3f}   max-M fixed: median={np.median(mf):.3f} "
              f"max={mf.max():.3f} | mix: median={np.median(mm):.3f} max={mm.max():.3f}")


if __name__ == '__main__':
    main()
