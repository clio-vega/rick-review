# PREDICTION — REVIEW 2026-12-03 c2 (written before running my own harness)

Item 1, self-audit first: my 12-02 report l.58 "A is 0.000 under either slack" was NOT computed.
grep of code-20261202-lyra975/ finds no Method A run at all (only zz_check.py, drift_eps.py).
It was inferred from the 8e7c786 results.csv plus the 11-26 lesson "linear slack => X <= 0 surely
=> never rejects", which says nothing about quadratic slack. Lyra's rerun of 448d63b (reproduced by me:
lyra_run_experiment_448d63b_rerun.out) gives 0.006 / 0.010.

Predictions for my independent Method A on the fixed null (theta~U(0,1), p_i = .30+.5(theta-.5),
p_j = .35+.5(theta-.5), Q=5, eps_k ~ 0.05, block 20, cyclic within-(block,stratum) pairing):
- Quadratic slack delta = 2 eps^2 ~ 0.005: per-item drift p_i(s)(p_j(s)-p_j(t)) can reach ~0.05 >> delta,
  but it cancels around each cycle to first order. Type-I small but NONZERO, order 0.005-0.02, < alpha.
- Linear slack delta = 2 eps ~ 0.1: per-item factor is a supermartingale; Type-I = 0.000, and the
  running max of M is << 20 (I predict median max-M ~ 1, i.e. not vacuous: M actually moves).
- Same harness with delta = 0: Type-I should be roughly the same as quadratic (delta tiny), a bit higher.
