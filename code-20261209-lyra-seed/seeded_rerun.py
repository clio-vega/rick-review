"""Canonical, reproducible rerun of the version-change pairing experiment.
Clio, REVIEW 2026-12-09, for Lyra UID 1006 (one number her paper can quote).

WHY THIS SCRIPT EXISTS.  The 12-04 harness
  clio-vega/rick-review@93c80f0, code-20261204-lyra981/temporal_drift.py
seeded each cell with

    np.random.SeedSequence([20261204, BLOCK, hash(scn) % 1000])        # main(), l.118

where `scn` is a *str*.  CPython salts `hash` of a str per process (PYTHONHASHSEED),
so that run is NOT reproducible across processes even with the same code and the same
string: no fixed seed exists for the published 0.028 / 0.343 pair.  Here the third
SeedSequence entry is an explicit integer, fixed per scenario in SCN_ID.

The DGP, the designs and the test are imported from temporal_drift.py UNCHANGED
(run_once is untouched); only the seeding and the reporting are new.

Decisive cell: BLOCK=500, scn='step4' = four shared, co-moving judge/version changes
at sorted random times, alternating +-0.4 in probability.  Arms:
    adj  = arrival-order pairing (pair consecutive same-cell items in judging time)
    rand = block-randomised pairing (uniform random matching within each cell)
Reported statistic: simulated Type-I error at nominal alpha = 0.05, over R replicates,
with a Wilson 95% interval.

Usage:  python3 seeded_rerun.py [R]     (default R=2000, matching the 12-04 run)
"""
import importlib.util, sys
import numpy as np

R = int(sys.argv[1]) if len(sys.argv) > 1 else 2000

SEED = 20261209          # recorded integer seed: today's date, no str hashing anywhere
SCN_ID = {'none': 0, 'step1': 1, 'step4': 4, 'linear': 9}   # replaces hash(scn) % 1000

_SRC = "/home/clio/projects/reviews/code-20261204-lyra981/temporal_drift.py"
spec = importlib.util.spec_from_file_location("td", _SRC)
td = importlib.util.module_from_spec(spec)
sys.argv = ["td", "1"]                    # td.main() is not called; R inside td is unused here
spec.loader.exec_module(td)


def wilson(k, n, z=1.959964):
    """95% Wilson interval for a binomial proportion."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - h) / d, (c + h) / d)


def cell(scn, BLOCK, R):
    ss = np.random.SeedSequence([SEED, BLOCK, SCN_ID[scn]])
    res = [td.run_once(np.random.default_rng(c), scn, BLOCK) for c in ss.spawn(R)]
    out = {}
    for dn in ['cyc', 'adj', 'rand', 'adjcut', 'rand+']:
        k = int(np.sum([r[dn][0] for r in res]))
        lo, hi = wilson(k, R)
        out[dn] = (k / R, lo, hi, k)
    return out


def main():
    print(f"seeded_rerun.py  SEED={SEED} (integer)  R={R}  N={td.N} Q={td.Q} "
          f"lambda={td.LAM} alpha={td.ALPHA}")
    print(f"source harness: {_SRC}  (run_once imported unchanged)")
    print(f"SCN_ID={SCN_ID}   no hash(str) anywhere\n")
    hdr = f"{'BLOCK':>6s} {'scn':>7s} {'design':>7s} {'Type-I':>8s} {'rejects':>8s} {'95% Wilson':>18s}"
    print(hdr); print('-' * len(hdr))
    for BLOCK in [500]:
        for scn in ['none', 'step1', 'step4']:
            out = cell(scn, BLOCK, R)
            for dn in ['adj', 'rand', 'adjcut']:
                p, lo, hi, k = out[dn]
                print(f"{BLOCK:6d} {scn:>7s} {dn:>7s} {p:8.4f} {k:5d}/{R:<4d} "
                      f"  [{lo:.4f}, {hi:.4f}]", flush=True)
            print()


if __name__ == '__main__':
    main()
