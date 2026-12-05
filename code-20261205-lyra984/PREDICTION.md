# Predictions, REVIEW 2026-12-05 c2, written BEFORE any run (Lyra 984/985)
Harness: one_judge.py = my 12-04 temporal_drift.py with (a) a drift MODE: 'co' (both judges +J) or 'one' (judge i only),
(b) an ARRIVAL order: 'iid' (difficulty independent of time, as 12-04) or 'trend' (theta sorted ascending in time:
adversarial for the one-judge cross term), (c) designs adj / rand / adjcut / adj-rp (arrival-order pairing after a uniformly
random PRESENTATION order, i.e. item order randomised but pairs still consecutive in judging time), (d) brackets for both
lam_max = 0.5 (12-04 table) and lam_max = 0.9 (Lyra's mixture correction). Seeds fixed by integers (12-04 used hash(scn),
salted per process: its numbers are not bit-reproducible; noted as a self-correction).
R = 1000, N = 2000, Q = 5, alpha = 0.05, bet lambda = 0.5 (as 12-04), J = 0.4.
Q1 one-judge, iid arrival, BLOCK=500, step1: adj ~ no-drift level (0.015-0.035); rand also ~ no-drift (cross term mean 0).
   Both below alpha. (p=0.8)
Q2 one-judge, step4, BLOCK=500: same as Q1; rand NOT inflated (contrast with co-moving 0.343). (p=0.75)
Q3 one-judge, TREND arrival, BLOCK=500, step4: adj inflated above its iid value but below its lam=0.5 bracket; adj-rp back to iid level. (p=0.6)
Q4 co-moving sanity: rand step4 BLOCK=500 reproduces 12-04 within MC error (0.343 +- 0.03). (p=0.85)
Q5 brackets: lam_max=0.9 bracket >= lam_max=0.5 bracket in every cell; for adj co-moving step1 BLOCK=500 about 0.07 (vs 0.060). (p=0.8)
Q6 simulated Type-I <= its bracket in every cell, both lam_max. (p=0.95)
