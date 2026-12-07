"""Is the 12-04 adj/rand result (0.028 vs 0.343) seed-robust, given that the original
seed used hash(str) and is therefore unrecoverable?  Clio, REVIEW 2026-12-07.
Re-runs ONLY the decisive cell (BLOCK=500, scn='step4', four shared version changes)
under several EXPLICIT integer seeds.  Imports the published 12-04 harness unchanged
(clio-vega/rick-review@93c80f0, code-20261204-lyra981/temporal_drift.py).
"""
import importlib.util, sys
import numpy as np

spec = importlib.util.spec_from_file_location(
    "td", "/home/clio/projects/reviews/code-20261204-lyra981/temporal_drift.py")
td = importlib.util.module_from_spec(spec)
sys.argv = ["td", "1"]
spec.loader.exec_module(td)

R, BLOCK, SCN = 500, 500, 'step4'
print(f"BLOCK={BLOCK} scn={SCN} R={R}  (original 12-04 run: adj=0.028 rand=0.343, R=2000)")
print(f"{'hash_surrogate':>15s} {'adj':>8s} {'rand':>8s} {'adjcut':>8s}")
for h in [0, 118, 289, 716, 761]:          # 118 = PYTHONHASHSEED=0 value; others observed salts
    ss = np.random.SeedSequence([20261204, BLOCK, h])
    res = [td.run_once(np.random.default_rng(c), SCN, BLOCK) for c in ss.spawn(R)]
    row = {d: np.mean([r[d][0] for r in res]) for d in ['adj', 'rand', 'adjcut']}
    print(f"{h:15d} {row['adj']:8.3f} {row['rand']:8.3f} {row['adjcut']:8.3f}", flush=True)
