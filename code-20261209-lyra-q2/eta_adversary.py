"""Q2 (Lyra UID 1011 sec 4 q2): is the pair e-process robust to an item-level,
unsigned grader perturbation of bounded RATE eta?   Clio, REVIEW 2026-12-09.

Pair e-process: M_r = prod_{rho<=r} (1 + lam (Y_rho - 2 delta)), Y in {-1,0,1};
reject when sup_r M_r >= 1/alpha.  A grader flip changes the Y of one pair.

THE OPTIMAL ADVERSARY IS POSITIONAL.  Writing L_rho = log(1+lam(Y_rho-2delta)) and
g_rho = log(1+lam(1-2delta)) - L_rho >= 0 for the gain from forcing pair rho to
Y=+1, the adversary with a budget of m flips maximises

      max_j [ sum_{rho<=j} L_rho  +  (sum of the m largest g_rho with rho <= j) ].

Choosing the m globally largest g (ignoring position) is NOT optimal and badly
understates the attack: a flip after the trajectory's high-water mark is worthless.
g takes only 3 distinct values here, so the prefix top-m sum is O(1) per j.
"""
import numpy as np

N, Q, LAM, ALPHA = 2000, 5, 0.5, 0.05
EPS = 1.0/(4*Q); DELTA = 2*EPS**2; THRESH = np.log(1/ALPHA)

def draw(rng):
    th = rng.random(N)
    pi = np.clip(0.30+0.50*(th-0.5), 0.02, 0.98)
    pj = np.clip(0.35+0.50*(th-0.5), 0.02, 0.98)
    Wi = (rng.random(N) < pi).astype(float); Wj = (rng.random(N) < pj).astype(float)
    k = np.minimum((th*Q).astype(int), Q-1)
    idx = np.argsort(k, kind='stable'); cnt = np.bincount(k, minlength=Q)
    al, bl, off = [], [], 0
    for q in range(Q):
        c = cnt[q]; blk = idx[off:off+c]; off += c; m = c//2
        al.append(blk[0:2*m:2]); bl.append(blk[1:2*m:2])
    a = np.concatenate(al); b = np.concatenate(bl)
    o = np.argsort(b, kind='stable'); a, b = a[o], b[o]
    Y = (Wi[a]-Wi[b])*(Wj[a]-Wj[b])
    hits = Wi[a]+Wi[b]+Wj[a]+Wj[b]
    return Y, hits

def sup_wealth(Y, hits, m, unsigned):
    L = np.log1p(LAM*(Y-2*DELTA)); tgt = np.log1p(LAM*(1-2*DELTA))
    g = np.maximum(tgt-L, 0.0)
    if not unsigned:                       # one-sided: only hit->miss flips allowed
        g = np.where((Y <= 0) & (hits < 4), g, 0.0)
    cs = np.cumsum(L)
    if m == 0:
        return max(0.0, cs.max())
    vals = np.unique(g[g > 0])[::-1]       # distinct positive gains, descending
    counts = np.cumsum(np.stack([(g == v).astype(np.int64) for v in vals]), axis=1)
    best = max(0.0, cs.max())
    rem0 = m
    take = np.zeros(len(cs))
    rem = np.full(len(cs), m, dtype=np.int64)
    for vi, v in enumerate(vals):
        t = np.minimum(counts[vi], rem)
        take += v*t; rem -= t
    best = max(best, float((cs + take).max()))
    return best

R = 1500
ss = np.random.SeedSequence([20261209, 77]).spawn(R)
runs = [draw(np.random.default_rng(c)) for c in ss]
npairs = len(runs[0][0])
print(f"N={N} items -> {npairs} pairs | lambda={LAM} alpha={ALPHA} R={R} | paired seeds")
print("OPTIMAL positional adversary (exact for this flip model)\n")
print(f"{'eta':>8s} {'flips':>6s} {'Type-I unsigned':>16s} {'Type-I one-sided':>17s}")
prev_u = -1
for eta in [0.0, 0.0005, 0.001, 0.002, 0.003, 0.005, 0.0075, 0.01, 0.02, 0.05]:
    m = int(round(eta*npairs))
    u = np.mean([sup_wealth(Y, h, m, True)  >= THRESH for Y, h in runs])
    s = np.mean([sup_wealth(Y, h, m, False) >= THRESH for Y, h in runs])
    mono = "" if u >= prev_u - 1e-12 else "  <<< NON-MONOTONE (bug)"
    prev_u = u
    print(f"{eta:8.4f} {m:6d} {u:16.3f} {s:17.3f}{mono}")
print()
print("Analytic: one flip multiplies wealth by at most")
kap = (1+LAM*(1-2*DELTA))/(1-LAM*(1+2*DELTA))
print(f"  kappa = (1+lam(1-2d))/(1-lam(1+2d)) = {kap:.4f}  at lambda={LAM}")
print(f"  so m = log(1/alpha)/log(kappa) = {np.log(1/ALPHA)/np.log(kap):.2f} flips suffice")
print(f"  to manufacture a rejection from wealth 1 -- independent of N.")
