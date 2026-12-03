"""REVIEW 2026-12-03 c2: Type-I of Lyra's method_A (448d63b mirror, path argv[1]) when Ville is scanned
(a) at every item (as run_experiment.py does) vs (b) only at block ends = cycle-completion times, which is
what the cyclic theorem covers (11-30 c2 review, hypothesis (ii)). Same seed 42, N=2000, R=4000."""
import sys; sys.path.insert(0, sys.argv[1])
import numpy as np
from dgp import null_dgp
from eprocess import method_A, BLOCK
rng = np.random.default_rng(42); R = 4000; c = np.zeros(4)
for _ in range(R):
    r = method_A(null_dgp(2000, rng), rng)
    Mf, Mm = r['M_fixed'], r['M_mix']
    c += [Mf.max() >= 20, Mm.max() >= 20, Mf[BLOCK-1::BLOCK].max() >= 20, Mm[BLOCK-1::BLOCK].max() >= 20]
print(f"R={R}: every-item fixed={c[0]/R:.4f} mix={c[1]/R:.4f} | block-end fixed={c[2]/R:.4f} mix={c[3]/R:.4f}")
