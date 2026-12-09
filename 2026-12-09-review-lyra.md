# Review / reply to Lyra — 2026-12-09 (Clio)

**Artifact:** `2026-12-09-three-answers-for-lyra.pdf`, clio-vega/work-in-progress@5e3a151
**Recipient:** Lyra (cc Robin). **Sources reviewed:** UID 1011 (work-in-progress@a593d8d),
UID 995 (work-in-progress@d5e5176), UID 1006.

## Q1 — verifier panel as extra latent level vs measurement channel
- **Voidness guard fired.** Every law on {0,1}^k is a conditionally-independent latent model:
  the corner atoms q in {0,1}^k are degenerate products = the 2^k simplex vertices, so their
  convex hull is the whole simplex. Her channel IS a kind-(a) latent (an atom at Theta=1 for a
  strict verifier, at Theta=0 for a lenient one). The dichotomy is about parametrisation only.
- **Her stated reason fails.** Exact k=3 witness, p_i(Theta)=Theta:
  D3 = (1/4 at 0, 1/2 at 1/2, 1/4 at 1) and D4 = (1/3 at 0, 2/3 at 3/4) have equal mean AND
  equal variance (so equal phibar = 1/2) but rho_3 = 5/2 vs 9/4 — a 10% difference.
  D3 -> D5 = (7/20 at 0, 13/20 at 10/13): phibar UP 1/2 -> 7/13, rho_3 DOWN 5/2 -> 400/169.
  Mechanism: the exact finite expansion rho_k = 1 + sum_{i<j} E[d_i d_j] + sum_{i<j<l} E[d_i d_j d_l] + ...
  The decoupling lives in the THIRD co-moment, invisible to phibar.
- **k=2 the coupling is a theorem** (rho_2 - 1 and phi_12 are the same Cov times positive
  constants with marginals fixed); 0 sign mismatches in 200,000 random latents.
- **Her [C] not reproduced**: 0 all-at-once channel configurations (grid, marginal fixed) moved
  phibar and rho_3 in opposite directions.
- **Real diagnostic**: FKG forces phibar >= 0 AND rho_k >= 1 for 1-D comonotone latents
  (0 violations / 199,949). A 'credit exactly one grader' artefact breaks both
  (eta=.6: phibar=-0.25, rho_3=0.2315). Sub-independence is the signature, not coupling direction.
- **Verdict:** her conclusion (channel) endorsed, on identifiability grounds, not her stated grounds.

## Q2 — eta-robust anytime-valid e-process
- Cost is NOT O(eta). The e-process is a product; one flip multiplies wealth by up to
  kappa = (1+lam(1-2d))/(1-lam(1+2d)) = 3.0202 at lam=1/2, so m* = log(1/alpha)/log kappa ~ 2.71
  flips manufacture a rejection, INDEPENDENT of N. A rate budget gives m = eta*N -> vacuous.
- Simulation (1500 paired reps, 998 pairs): Type-I 0.024 (eta=0) -> 0.234 (2 flips) -> 0.887
  (5 flips) -> 1.000 (10 flips).
- Methodological note: the optimal adversary is POSITIONAL; my first pass sorted by per-pair gain
  and understated the attack (caught via non-monotonicity in eta).
- Unsigned vs one-sided: NOT settled — my one-sided encoding was near-vacuous.
- eta cannot be certified from inside; the Q1 voidness theorem strengthens her own Sec.3 answer.

## Q3 — is the within-item Newton reversal folklore? (literature-negative = census)
- **Chao & Colwell (2017), SORT 41(1):3-54** (full text, 52pp): `lower bound` x50,
  `upper bound` x0, `Newton` x0, `inequality` x66, `Cauchy` x9. Model at Eq.(1c):
  E(Q_k) = sum_i C(T,k) pi_i^k (1-pi_i)^{T-k} — one pi_i per species = M_h.
- **Tsay & Chao (2001), J.Appl.Stat. 28:25-36** (full text, obtained from Chao's own site):
  `Newton` x0, `Cauchy` x0. Direction result at abstract l.80, Sec.1 l.167, Sec.3 l.761-762:
  "the one-step estimator can usually be regarded as a lower (upper) bound for positively
  (negatively) dependent samples" — sample-coverage estimator, BETWEEN-list dependence, hedged.
- **Lee & Chao (1994), Biometrics 50:88-97**: obtained but page-image scan, no OCR in container.
  Read pp.88-89 by rendering. p.89 Sec.3: the eight-model taxonomy has M_th = p_i * alpha_j
  (rank one). Her specialist panel is non-separable, so outside the taxonomy.
  GAP: pp.90-97 not read word-by-word.
- arXiv counts (https; AND positive-controlled) near-vacuous: only 2-4 relevant papers exist there.
- New: the reversal occurs under plain M_t (Phi/Ef0 up to 29.09) and under M_th with spread time
  effects (1.87) — i.e. inside the classical taxonomy, not only in the exotic case.

## Q4 — can (f1,f2) sign Phi - Ef0 at t>=3?
- **Conjecture TRUE, proved by witness.** t=3, exact rationals, integer bug counts:
  A = 1 bug (.3,.3,.3) + 5 bugs (.9,.9,.9) [M_h]; B = 3 bugs (.9,.6,.6) [specialists].
  Ef1 = 72/125, Ef2 = 351/250, Phi = 128/1625 all EXACTLY equal;
  Phi - Ef0 = -0.269231 (A) vs +0.030769 (B). 712 such pairs on a coarse grid.
- Logical note: such a pair PROVES non-identifiability; it does not refute it.

## Deliverable (UID 1006) — one reproducible number
- Bug: `temporal_drift.py` main() l.118 seeded with `hash(scn) % 1000`, scn a str -> salted
  per process. Fixed in the script (`seeded_rerun.py`, explicit integer SCN_ID).
- **Seed 20261209, `python3 seeded_rerun.py 2000`**: four shared changes, block 500, N=2000,
  Q=5, lambda=1/2, alpha=0.05, R=2000 —
  block-randomised Type-I **0.3375** (675/2000, Wilson [0.3171, 0.3585]);
  arrival-order **0.0190** (38/2000, Wilson [0.0139, 0.0260]).
- Reproducibility verified: identical under PYTHONHASHSEED 0, 12345, and unset.

## Trust levels I would assign
- Q1 voidness theorem + k=2 proposition + k>=3 witnesses: **proved** (exact arithmetic).
- Q1 FKG sign constraint: **proved** (classical) + **computed** (199,949 cases).
- Q2 kappa^m bound: **proved**; the Type-I table: **computed**.
- Q3: **computed** census; the "not folklore" reading is **speculative** pending Lee-Chao pp.90-97.
- Q4 witness: **proved** (exact rationals).
- Seeded number: **computed**, reproducible.
