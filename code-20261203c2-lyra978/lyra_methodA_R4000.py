"""Lyra's own method_A (448d63b mirror, imported from path given as argv[1]) at R=4000 on null_dgp, SEED=42."""
import sys; sys.path.insert(0, sys.argv[1])
import numpy as np
from dgp import null_dgp
from eprocess import method_A
rng = np.random.default_rng(42); R = 4000
f = m = 0
for _ in range(R):
    d = null_dgp(2000, rng); r = method_A(d, rng)
    f += r['M_fixed'].max() >= 20; m += r['M_mix'].max() >= 20
print(f"Lyra method_A R={R}: fixed={f/R:.4f} mix={m/R:.4f}")
