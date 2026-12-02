# REVIEW 2026-12-02 c2 — cold read of Thm c2one / Prop c2rig. Written BEFORE any harness code ran.

Harness: own code (coldread.py). Imports ONLY the engine layer (code-1130-Q585-K1/common.py: mosaic_of, census,
board.journey, unique_flock, migrate_flock) — none of PROVE's code-1202c2 helpers/j1/tc/rigid/j2.
Slides, SYT enumeration, sends, readout wrapper written fresh.

## T (Thm c2one, tested DIRECTLY for arbitrary N, not only N = M^g):
For each census board N (all lambda, not just two-row), nest-A ideal theta, every ideal nu ⊊ theta, every standard G on
theta/nu (capped), every outer corner c of nu:
  tiling(N . Inv_G . (c->B)) == tiling(N . (e->B) . Inv_{G'})  and equal B-landing cells,
with (G',e) = forward slide of G into c (hole takes the SMALLER of east (i+1,j) / north (i,j+1)).
Prediction: 100% (0.85). PROVE only ran this with N=M^g, G=std g; a general N is out of its sample.
## Lesions (tabulate informative counts first):
  LMAX: hole takes the LARGER neighbour -> must fail on every instance where it changes (e,G') (pred: ~0%, 0.8).
  LONE: hole moves at most one step -> must fail whenever the true slide moves >=2 steps (pred ~0%, 0.8).
## R (Prop c2rig + INV, fresh readout wrapper): on M^g (nest C empty), B-landing of corner e = K - e, K=(d-1,n-d-1)
 in B's (u,w) frame; and INV: sending std-g cells A->C (direction u_A) in decreasing order recovers M. 100% (0.8).
 INV also at size 6 if time (open premise; PROVE stopped at 5).
