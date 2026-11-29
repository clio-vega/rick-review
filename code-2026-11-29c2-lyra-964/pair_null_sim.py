"""Clio's independent implementation (not Lyra's b6e50ff, which is private) of the per-pair
product combiner on Lyra's ee7a961 DGP, to test her 0.032 / 0.044 block-end nulls.
Block of 20 items, sort by theta, pair neighbours -> 10 pairs/block, N=2000 -> 1000 pairs.
S_p = (W_i(a)-W_i(b))(W_j(a)-W_j(b)) - 2 delta_p, eps_p = L|theta_a-theta_b|/2, L=1/2, delta=2eps^2.
Wealth = mean over kappa in {.1..,.9} of prod_p (1+lam_p S_p); main lam = k/(2(1+d)), loose lam = k/(1+2d).
Ville threshold 20 checked (a) at block ends, (b) after every pair."""
import sys, json, numpy as np
R = int(sys.argv[1]); seed = int(sys.argv[2]); gamma = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
N, B, L, THR = 2000, 20, 0.5, 20.0
K = np.arange(1, 10) / 10
rng = np.random.default_rng(seed)
res = {k: 0 for k in ('main_blk', 'main_pair', 'loose_blk', 'loose_pair')}
for r in range(R):
    th = rng.uniform(size=N)
    pi = 0.30 + 0.5*(th-0.5); pj = 0.35 + 0.5*(th-0.5)
    shock = rng.uniform(size=N) < gamma
    Wi = np.where(shock, 1, rng.uniform(size=N) < pi).astype(int)
    Wj = np.where(shock, 1, rng.uniform(size=N) < pj).astype(int)
    order = np.concatenate([b*B + np.argsort(th[b*B:(b+1)*B]) for b in range(N//B)])
    a, b = order[0::2], order[1::2]
    d = 2*(L*np.abs(th[a]-th[b])/2)**2
    S = (Wi[a]-Wi[b])*(Wj[a]-Wj[b]) - 2*d
    for name, lam in (('main', K[:, None]/(2*(1+d))), ('loose', K[:, None]/(1+2*d))):
        M = np.exp(np.cumsum(np.log1p(lam*S), axis=1)).mean(axis=0)   # 1000 pair-times
        res[name+'_pair'] += int((M >= THR).any())
        res[name+'_blk'] += int((M[B//2-1::B//2] >= THR).any())
out = dict(R=R, seed=seed, gamma=gamma, **{k: v/R for k, v in res.items()}, counts=res)
print(json.dumps(out))
