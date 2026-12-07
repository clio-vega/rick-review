"""Fresh independent check of Lyra UID 998's in-cell pairing caveat (Clio, REVIEW 2026-12-07).

Written from the paper's definitions (cofailure-eprocess-2026-11/main.tex, sec:method
lines 318-326 and sec:worked lines 436-441), NOT from Lyra's 2026-12-06 script.

Null DGP (static, no drift):  theta per item, p_i = 0.30+0.50(theta-0.5),
p_j = 0.35+0.50(theta-0.5), clipped to [0.02,0.98] (never binds on theta in [0,1]).
W_i, W_j independent Bernoulli given theta  (Assumption 1 + conditional independence).

Pair factor (involutive pairing, paper eq. in sec:method):
    Y_{s,t} = (W_i^s - W_i^t)(W_j^s - W_j^t) - 2 delta,   e = 1 + lambda * Y,
with Q equal-width theta bins, design half-range eps = (slope * binwidth)/2 = 1/(4Q),
delta = 2 eps^2.  Wealth is the running product over pairs ORDERED BY COMPLETION
(the later-arriving item); reject at level alpha if sup_r M_r >= 1/alpha.

Arms differ ONLY in which items may be paired:
    across : pair arrivals (0,1),(2,3),... ignoring the stratum  -> pairs cross cells
    incell : pair consecutive arrivals of the SAME stratum       -> pairs never cross

Independent choices vs Lyra's script: different seed base, vectorised in-cell pairing
via argsort(stable), parity-based edge adversary, clipping applied explicitly.
Usage: python3 incell_fresh.py [R]
"""
import sys
import numpy as np

R = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
N, Q, LAM, ALPHA = 2000, 5, 0.5, 0.05
EPS = 1.0 / (4 * Q)          # 0.05  = slope(1/2) * binwidth(1/Q) / 2
DELTA = 2 * EPS ** 2         # 0.005
LOG_THRESH = np.log(1.0 / ALPHA)
SEED = 777_20261207          # deliberately not Lyra's 20261206


def marginals(theta):
    return (np.clip(0.30 + 0.50 * (theta - 0.5), 0.02, 0.98),
            np.clip(0.35 + 0.50 * (theta - 0.5), 0.02, 0.98))


def stratum(theta):
    return np.minimum((theta * Q).astype(int), Q - 1)


# ---------- presentation orders (theta as a function of arrival index) ----------

def order_iid(rng):
    return rng.random(N)


def order_alt_EH(rng):
    """easy/hard alternation: E ~ U(0,0.2) on even arrivals, H ~ U(0.8,1) on odd."""
    theta = np.empty(N)
    even = np.arange(N) % 2 == 0
    theta[even] = 0.0 + 0.2 * rng.random(even.sum())
    theta[~even] = 0.8 + 0.2 * rng.random((~even).sum())
    return theta


def order_edge_in_cell(rng):
    """adversary aimed at the in-cell arm: stratum uniform per item; within a stratum,
    consecutive arrivals sit on OPPOSITE edges of that bin."""
    k = rng.integers(0, Q, size=N)
    # parity of each item's position among its own stratum's arrivals
    pos = np.empty(N, dtype=int)
    for q in range(Q):
        m = k == q
        pos[m] = np.arange(m.sum())
    lo, hi = k / Q, (k + 1) / Q
    return np.where(pos % 2 == 0, lo + 1e-3, hi - 1e-3)


# ---------- pairings: return (a, b) completion-ordered, a arrives before b ----------

def pair_across(st):
    a = np.arange(0, N - 1, 2)
    return a, a + 1


def pair_incell(st):
    idx = np.argsort(st, kind="stable")          # arrival order preserved inside each stratum
    counts = np.bincount(st, minlength=Q)
    a_list, b_list = [], []
    off = 0
    for q in range(Q):
        c = counts[q]
        blk = idx[off:off + c]
        off += c
        m = c // 2
        a_list.append(blk[0:2 * m:2])
        b_list.append(blk[1:2 * m:2])
    a = np.concatenate(a_list)
    b = np.concatenate(b_list)
    o = np.argsort(b, kind="stable")             # order pairs by completion
    return a[o], b[o]


def one_run(rng, gen, pf):
    theta = gen(rng)
    pi, pj = marginals(theta)
    Wi = (rng.random(N) < pi).astype(float)
    Wj = (rng.random(N) < pj).astype(float)
    a, b = pf(stratum(theta))
    Y = (Wi[a] - Wi[b]) * (Wj[a] - Wj[b]) - 2 * DELTA
    logM = np.cumsum(np.log1p(LAM * Y))
    meanEY = np.mean((pi[a] - pi[b]) * (pj[a] - pj[b]) - 2 * DELTA)
    return max(0.0, logM.max()) >= LOG_THRESH, meanEY


ORDERS = [("iid", order_iid), ("alt-EH", order_alt_EH), ("edge-in-cell", order_edge_in_cell)]
ARMS = [("across", pair_across), ("incell", pair_incell)]


def main():
    print(f"R={R} N={N} Q={Q} lambda={LAM} eps={EPS} delta={DELTA} alpha={ALPHA} seed={SEED}")
    print(f"{'order':14s} {'arm':8s} {'meanEY':>10s} {'Type-I':>8s} {'MCSE':>7s}")
    for oi, (oname, gen) in enumerate(ORDERS):
        for ai, (aname, pf) in enumerate(ARMS):
            ss = np.random.SeedSequence([SEED, oi, ai])
            res = [one_run(np.random.default_rng(c), gen, pf) for c in ss.spawn(R)]
            rej = np.mean([r[0] for r in res])
            ey = np.mean([r[1] for r in res])
            se = np.sqrt(max(rej * (1 - rej), 1e-12) / R)
            print(f"{oname:14s} {aname:8s} {ey:+10.5f} {rej:8.4f} {se:7.4f}", flush=True)


if __name__ == "__main__":
    main()
