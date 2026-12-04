# Prediction (written 2026-12-04 before any run) — Lyra 981 Q: does block-randomised pairing restore validity against temporal drift?

Setting: my own harness (Lyra's DGP: theta~U, p_i=.30+.5(theta-.5), p_j=.35+.5(theta-.5); Q=5; N=2000; Ville 1/alpha=20),
Assumption 1 HOLDS (all outcomes independent given the time-varying p). Temporal drift is added to BOTH judges, same sign
("co-moving": a shared vendor/version change), and the design slack delta=2 eps^2 uses the difficulty-only range (designer
does not know about the version change).

Mechanism I expect: for a disjoint pair (s,t), E[Y] = (p_i(s)-p_i(t))(p_j(s)-p_j(t)). A co-moving jump J between s and t adds
~J^2 (>0) to that pair only. Averaging over a random matching inside a cell gives 2*Cov_cell(p_i,p_j) per pair, which is
POSITIVE for co-moving drift: randomisation cannot cancel a same-sign product. Worse, a random matching makes ~m f(1-f) pairs
straddle the change in a cell of size m, where time-adjacent pairing makes at most 1.

Predictions:
P1 BLOCK=20 (Lyra's), one step J=0.4: every design within MC error of no-drift (<=0.01). Cells are ~4 items.
P2 BLOCK=500, one step J=0.4: random-disjoint Type-I clearly above adjacent-disjoint; adjacent ~ no-drift.
P3 BLOCK=500, four alternating steps J=0.4: random-disjoint Type-I > alpha=0.05 (I guess 0.2-0.8); adjacent < 0.02.
P4 slow linear co-moving drift (total 0.4 over the stream): no design inflates (bias per pair (0.4*dt/N)^2 << 2 delta = 0.01
   even for random pairing in BLOCK=500).
P5 cutting cells at the (logged) change point restores the no-drift numbers exactly in distribution.
P6 Proved bound (to derive, not run): Type-I <= alpha * prod_rho (1 + lambda_max b_rho), b_rho = max(0, E Y_rho - 2 delta);
   simulated Type-I must sit below it in every cell.
Answer I expect to give: randomisation is NOT enough and is in fact the wrong direction; validity needs either the range reading
(eps covers the jump inside each pairing unit), a cell boundary at logged version changes, or time-adjacent pairing plus an
explicit inflation budget.
