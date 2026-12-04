"""Lyra 981 question: is block-randomised pairing enough against temporal drift?  Clio, REVIEW 2026-12-04.
Own harness (no import of Lyra's code). Assumption 1 holds: all W independent given the time-varying p.
Drift is co-moving (both judges, same sign): a shared vendor/version change.
Designs:
  cyc   : Lyra's simulated design, cyclic partner within (block, stratum) cell, per-item factor, Ville at every item
  adj   : disjoint pairs, consecutive same-cell items in arrival order, pair factor, Ville at pair completions
  rand  : disjoint pairs from a uniform random matching of each cell (drawn independently of outcomes), pair factor
  adjcut: adj, but cells also split at the (logged) change points
  rand+ : rand with the 'range reading' slack: eps per cell includes the temporal range of p inside the cell (oracle)
Also reports the proved bound  Type-I <= E[min(1, alpha * prod_rho (1 + lam*b_rho))],  b_rho = max(0, E Y_rho - 2 delta).
Usage: python3 temporal_drift.py R
"""
import sys
import numpy as np

R = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
N, Q, ALPHA, LAM = 2000, 5, 0.05, 0.5
THRESH = 1 / ALPHA


def base_probs(theta):
    return 0.30 + 0.5 * (theta - 0.5), 0.35 + 0.5 * (theta - 0.5)


def drift(scn, rng):
    """temporal co-moving offset d(s) and change points"""
    s = np.arange(N)
    if scn == 'none':
        return np.zeros(N), []
    if scn == 'step1':
        tau = int(rng.integers(1, N))
        return 0.4 * (s >= tau), [tau]
    if scn == 'step4':  # alternating +J, -J, +J, -J at sorted random times
        taus = np.sort(rng.choice(np.arange(1, N), 4, replace=False))
        d = np.zeros(N)
        for k, tau in enumerate(taus):
            d += (0.4 if k % 2 == 0 else -0.4) * (s >= tau)
        return d, list(taus)
    if scn == 'linear':
        return 0.4 * s / N, []
    raise ValueError(scn)


def cells(stratum, block, epoch):
    key = {}
    for s in range(N):
        key.setdefault((block[s], stratum[s], epoch[s]), []).append(s)
    return list(key.values())


def run_once(rng, scn, BLOCK):
    theta = rng.random(N)
    bi, bj = base_probs(theta)
    k = np.minimum((theta * Q).astype(int), Q - 1)
    # design eps from the difficulty-only range per stratum (designer does not know about the drift)
    eps_q = np.array([max(np.ptp(bi[k == q]), np.ptp(bj[k == q])) / 2 if (k == q).any() else 0 for q in range(Q)])
    d, taus = drift(scn, rng)
    pi, pj = np.clip(bi + d, 0.02, 0.98), np.clip(bj + d, 0.02, 0.98)
    Wi = (rng.random(N) < pi).astype(float)
    Wj = (rng.random(N) < pj).astype(float)
    block = np.arange(N) // BLOCK
    epoch0 = np.zeros(N, dtype=int)
    epochc = np.searchsorted(np.array(taus, dtype=int), np.arange(N), side='right') if taus else epoch0
    out = {}

    # --- cyc: per-item factor, Lyra's simulation design
    t = -np.ones(N, dtype=int)
    for c in cells(k, block, epoch0):
        if len(c) >= 2:
            for a, s in enumerate(c):
                t[s] = c[(a + 1) % len(c)]
    bet = t >= 0
    delta = 2 * eps_q[k] ** 2
    X = np.where(bet, Wi * Wj - Wi * Wj[np.where(bet, t, 0)] - delta, 0.0)
    lam = np.minimum(LAM, 1 / (1 + delta))
    out['cyc'] = (np.cumsum(np.log1p(lam * X)).max() >= np.log(THRESH), np.nan)

    def pair_design(cs, randomise, oracle):
        pairs = []
        for c in cs:
            c = list(c)
            if randomise:
                c = list(rng.permutation(c))
            for a in range(0, len(c) - 1, 2):
                pairs.append((c[a], c[a + 1], c))
        # order by completion (later item)
        pairs.sort(key=lambda p: max(p[0], p[1]))
        logM, best, logC = 0.0, 0.0, 0.0
        for s, u, c in pairs:
            q = k[s]
            if oracle:   # range reading: half-range of p over the whole cell (difficulty + time)
                cc = np.array(c)
                e = max(np.ptp(pi[cc]), np.ptp(pj[cc])) / 2
            else:
                e = eps_q[q]
            dl = 2 * e ** 2
            lm = min(LAM, 1 / (1 + 2 * dl))
            Y = (Wi[s] - Wi[u]) * (Wj[s] - Wj[u])
            logM += np.log1p(lm * (Y - 2 * dl))
            best = max(best, logM)
            EY = (pi[s] - pi[u]) * (pj[s] - pj[u])
            logC += np.log1p(lm * max(0.0, EY - 2 * dl))
        return best >= np.log(THRESH), min(1.0, ALPHA * np.exp(logC))

    cs0 = cells(k, block, epoch0)
    out['adj'] = pair_design(cs0, False, False)
    out['rand'] = pair_design(cs0, True, False)
    out['adjcut'] = pair_design(cells(k, block, epochc), False, False)
    out['rand+'] = pair_design(cs0, True, True)
    return out


def main():
    designs = ['cyc', 'adj', 'rand', 'adjcut', 'rand+']
    print(f"R={R} N={N} Q={Q} lam={LAM} alpha={ALPHA}; cells: Type-I [proved bound E min(1, alpha*C)]")
    for BLOCK in [20, 500]:
        for scn in ['none', 'step1', 'step4', 'linear']:
            ss = np.random.SeedSequence([20261204, BLOCK, hash(scn) % 1000])
            res = [run_once(np.random.default_rng(c), scn, BLOCK) for c in ss.spawn(R)]
            row = []
            for dn in designs:
                rej = np.mean([r[dn][0] for r in res])
                bd = np.nanmean([r[dn][1] for r in res]) if dn != 'cyc' else np.nan
                row.append(f"{dn}={rej:.3f}" + ("" if np.isnan(bd) else f"[{bd:.3f}]"))
            print(f"BLOCK={BLOCK:4d} {scn:7s} " + "  ".join(row), flush=True)


if __name__ == '__main__':
    main()
