"""Exact check of Lyra 969 §3 (cyclic pairing), written independently before reading her scripts.

X_s = Wi^s (Wj^s - Wj^{s+1}) - delta, s mod k; all 2k Bernoullis independent.
Marginals pi(s) in [pbar_i - eps, pbar_i + eps], pj(s) in [pbar_j - eps, pbar_j + eps].
E[prod_s (1+lam X_s)] is multilinear in every marginal => max over the box is at a corner.
Brute force: all 2^{2k} outcomes x all 2^{2k} corners (no transfer matrix, no integrating out).
"""
import itertools, sys
import numpy as np

def outcomes(k):
    W = np.array(list(itertools.product([0, 1], repeat=2 * k)), dtype=float)
    return W[:, :k], W[:, k:]          # Wi, Wj

def block_factor_prod(Wi, Wj, lam, delta):
    D = Wj - np.roll(Wj, -1, axis=1)   # Wj^s - Wj^{s+1}
    X = Wi * D - delta
    return np.prod(1 + lam * X, axis=1), X.sum(axis=1), (1 + lam * X).min()

def corner_probs(k, pbi, pbj, eps, W):
    C = np.array(list(itertools.product([-1, 1], repeat=2 * k)), dtype=float)
    P = np.concatenate([pbi + eps * C[:, :k], pbj + eps * C[:, k:]], axis=1)  # corners x 2k
    logp, log1 = np.log(P), np.log(1 - P)
    return np.exp(logp @ W.T + log1 @ (1 - W).T), P   # corners x outcomes

def run(k, eps, delta_fn, lams_frac, centres):
    Wi, Wj = outcomes(k)
    W = np.concatenate([Wi, Wj], axis=1)
    worst = (-np.inf, None)
    minfactor = np.inf
    for pbi, pbj in centres:
        if not (eps < pbi < 1 - eps and eps < pbj < 1 - eps):
            continue
        Pm, P = corner_probs(k, pbi, pbj, eps, W)
        delta = delta_fn(eps, k)
        lam_max = 1 / (1 + delta)
        for f in lams_frac:
            lam = f * lam_max
            prod, _, mf = block_factor_prod(Wi, Wj, lam, delta)
            minfactor = min(minfactor, mf)
            E = Pm @ prod
            i = int(np.argmax(E))
            if E[i] - 1 > worst[0]:
                worst = (E[i] - 1, (pbi, pbj, lam, P[i].round(4).tolist()))
    return worst, minfactor

if __name__ == "__main__":
    lams = [1e-3, 1e-2, 0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0]
    grid = [0.15, 0.3, 0.5, 0.7, 0.85]
    centres = [(a, b) for a in grid for b in grid]
    variants = {
        "5eps2 (claim b)": lambda e, k: 5 * e * e,
        "2eps2 (per-item value)": lambda e, k: 2 * e * e,
        "1.8eps2 (lesion)": lambda e, k: 1.8 * e * e,
        "2eps2(k-1)/k*0.9 (lesion, below 1st-order)": lambda e, k: 0.9 * 4 * e * e * (k // 2) / k,
    }
    for k in range(2, 7):
        for eps in [0.05, 0.1, 0.2, 0.25 if k < 6 else 0.2]:
            for name, fn in variants.items():
                (w, info), mf = run(k, eps, fn, lams, centres)
                print(f"k={k} eps={eps:<5} {name:<44} max(E-1)={w:+.3e} minfactor={mf:.3f} at lam={info[2]:.4g} centre={info[:2]}")
        sys.stdout.flush()
