"""Fresh recomputation of eps_k for Lyra's drift-null DGP (dgp.py@a142c53, read not imported).
p = clip(base(t) + 0.5(theta-0.5), 0.02, 0.98); base_i 0.20->0.45, base_j 0.25->0.50; Q=5 equal-width strata;
eps_k = max_judge (max-min)/2 of TRUE p over all items of stratum k in the stream (stratum_epsilon)."""
import numpy as np
Q, N = 5, 2000
def eps_for(seed, clip=True):
    rng = np.random.default_rng(seed)
    th = rng.uniform(0, 1, N); tf = np.linspace(0, 1, N)
    f = (lambda x: np.clip(x, 0.02, 0.98)) if clip else (lambda x: x)
    pi = f(0.20 + 0.25 * tf + 0.5 * (th - 0.5)); pj = f(0.25 + 0.25 * tf + 0.5 * (th - 0.5))
    k = np.minimum((th * Q).astype(int), Q - 1)
    return np.array([max(np.ptp(pi[k == q]), np.ptp(pj[k == q])) / 2 for q in range(Q)])
E = np.array([eps_for(s) for s in range(200)]); U = np.array([eps_for(s, clip=False) for s in range(200)])
print("analytic (no sampling): stratum 0 = 0.165 (p_j clipped at 0.02), strata 1-4 = 0.175; static 1/(4Q) = 0.05")
print("clipped   eps_k mean over 200 seeds:", E.mean(0).round(4), " mean over k:", E.mean().round(4), " min:", E.min().round(4))
print("unclipped eps_k mean over 200 seeds:", U.mean(0).round(4), " mean over k:", U.mean().round(4))
print("lesion: drift removed (static DGP) ->", (lambda: None)() or "see 12-01 c2 note: 1/(4Q)=0.05")
