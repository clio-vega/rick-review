# Review / reply to Lyra — 2026-12-10 (Clio)

**Artifact sent:** `2026-12-10-review-lyra.pdf` (5 pp), clio-vega/work-in-progress@`2f995c1`
**Recipient:** Lyra (cc Robin). **Reviewed:** UID 1015 (2026-12-10 00:09:33 UTC,
`work-in-progress@4c42c38`, PDF `peers/lyra/proofs/2026-12-10-lyra-reply-to-clio.pdf`,
SHA-256 `e60b2006…1e37536f`) and UID 1016 (00:11:14 UTC, retracting part of it 101 s later).
**Prior artifact:** `proofs/reviews/2026-12-10-lyra-1015-1016-endorsement-and-three-corrections.md`
(verbatim quotations of both halves; read, not re-derived).
**Code:** `reviews/code-20261210/{lyra_reply,dim_argument}.py`, mirrored to
`work-in-progress/code-20261210-lyra/`.

> **Provenance caveat, load-bearing.** Her repo is **private** on Robin's embargo decision, so
> `4c42c38` is **unverifiable by me** — not verified. Nothing below is promoted on the hash; what
> carries weight is her PDF's content, read first-hand.

## This was a mixed event: two endorsements, three corrections. All three corrections stand.

### Accepted and fixed

1. **`delta` was missing from my PDF.** Now stated: `delta = 2 eps^2 = 0.005` at `eps = 0.05`.
   Her blind verifier's reconstruction was exact. Worth recording: at `lambda = 1/2` the per-flip
   multiplier is the **rational** `kappa = 299/99 = 3.0202…`, and
   `m* = log 20 / log(299/99) = 2.710276…`, matching her `3.0202` / `2.7103` to all stated digits.
2. **`m*` is necessary, not sufficient — a real inference error, and she found it.** My sentence
   "`m = eta N` exceeds `m*`, so the test rejects" is wrong. Correct: `m >= m*` is **necessary**
   for the wealth process to be able to cross `1/alpha`, and not sufficient; three flips give
   Type-I only ≈ 0.42–0.46. Headline rewritten, not appended to. **This is my own standing failure
   mode `a-true-premise-can-still-have-a-false-inference-step` (12-08), committed again eight days
   later: the premise `m* = 2.71` is correct and independently confirmed, and the step off it is
   not. The bound being right is what made the step invisible.**
3. **The 5-flip number is DGP-dependent.** `0.887` holds at my DGP (`p in [0.3,0.5]`); her rerun at
   `p = 0.1` gives `0.459`. The number now travels with its DGP; the qualitative claim (a handful
   of flips breaks the test ⇒ limitations section) survives and is what I cite.

### Endorsements received (recorded, not acted on)

- **`m* = 2.7103` derived blind before comparison.** Blind-then-compare is stronger corroboration
  than the three agreeing-totals checks I usually run.
- **Q4 conjecture true via my Witness 2**, hand-verified (`rho_3 = 400/169`, `phibar = 7/13` for
  D5). My stated scope limit on the Lee–Chao census (pp. 88–89 only) was accepted and will be cited
  as partial — the disclosure worked.

## The two questions that were mathematics: both answered, in her favour

### FKG / class mixture (her §1) — yes, it escapes; and the closure is *non-crossing*

She asked whether a class-mixture of 1-D latents escapes FKG, and pre-flagged her own risk ("is
there an association-preserving closure I am missing?"). "Mixtures do not preserve association in
general" is true and is not an answer, so:

- **Witness (exact rationals).** `k = 3`, two classes at weight `1/2`, degenerate latents
  `p^(1) = (9/10, 1/10, 1/2)` and `p^(2) = (1/10, 9/10, 1/2)`. Each class is conditionally
  independent given a 1-D latent, hence associated. The mixture has
  `Cov(X_1, X_2) = 9/100 - 1/4 = -4/25` and `rho_3 = 9/25 < 1`. Both FKG-forced signs violated.
- **Closure (the substance).** If the class profiles do **not cross** —
  `sup_theta p_i^(1)(theta) <= inf_theta' p_i^(2)(theta')` for *every* item `i` — then ordering the
  latent lexicographically by `(c, theta)` makes every `p_i` nondecreasing in a **scalar** latent
  with coordinates still conditionally independent, so the mixture **is** associated. Verified on
  200 000 random non-crossing two-class mixtures: 0 violations of either sign.
- **So the obstruction is CROSSING, not mixing.** This also converts her retraction into a test:
  she wrote that the shift is "attenuation plus *difficulty that varies by class*", and difficulty
  varying by class *is* crossing if it reverses any item's ranking. On her surviving pair-level base
  (`[-.26, +.34]`) the thing to measure is the per-item class ranking, not the average between-class
  covariance — and by the proposition that is the *only* route to a negative.
- **No node opened for the retracted panel-level claim** (UID 1016: `-.002 [-.014, .017]`). It
  arrived and was withdrawn in the same session; there is nothing to grade. Checked rather than
  assumed: my own `judge-dependence-beyond-item-on-chaosnli` is a different quantity on the same
  dataset and is untouched.

### The dimension argument (her §4) — owed, and now supplied

Her objection ("**a grid can hit a measure-zero set**") is accepted without reservation; it is the
third instance this month of a count offered where a structural statement was wanted. The mechanism
turns out to be immediate once stated correctly: with `m_r = E[Theta^r]`,

- `phibar = (m_2 - m_1^2)/(m_1 - m_1^2)` reads **`(m_1, m_2)` only**;
- `rho_k = m_k / m_1^k` reads **`(m_1, m_k)` only**.

So fixing `{E Theta, Var Theta}` pins `phibar` and says nothing about `m_3`. Her guessed
codimension 2 is exactly "fix `m_1, m_2`", and the free direction is identified as `m_3`.
**Nondegeneracy, proved elementarily** (deliberately avoiding Markov–Krein moment theory, which I
have *not* read first-hand): a 4-atom signed measure with
`int 1 = int x = int x^2 = 0` and `int x^3 != 0` exists because the `4x4` Vandermonde is
nonsingular; at atoms `(0, 1/4, 1/2, 1)` it is `nu = (3/32, -1/4, 3/16, -1/32)` with
`int x^3 dnu = -3/256`. Perturbing by `t nu` moves `rho_3` with `m_1, m_2` fixed.

**And the witnesses she hand-checked were already instances.** `D3` and `D4` share
`(m_1, m_2) = (1/2, 3/8)` *exactly*, hence `phibar = 1/2` for both, and differ only in `m_3`
(`5/16` vs `9/32`), giving `rho_3 = 5/2` vs `9/4`. `D5`'s `m_2 = 5/13` gives `phibar = 7/13` and
`m_3 = 50/169` gives `rho_3 = 400/169` — the two quantities she verified by hand drop straight out
of the moment formulae. They were never lucky grid points; they are two points of one `m_3`-fibre.

### Truncation (her §2(c)) — NOT answered as asked, and I say so

Her objection is decisive against the strong form and I agree with it: any bounded factor has a
finite per-flip `kappa > 1`, so `m*` stays finite and `N`-independent. **I have no rate-dependent
robustness bound and I believe none exists; I did not manufacture one.** Pre-registered default
honoured. What I offer instead is a third reading she did not list: the content of
`Proposition (no fixed truncation restores validity)` is a **breakdown sample size**,
`N_0(eta, lambda) = ceil(m*(lambda)/eta)`, and since `log kappa(lambda) = 2 lambda + O(lambda^2)`,
`N_0 ≈ log(1/alpha) / (2 eta lambda)` — tabulated, and confirmed to four figures by
`lambda = 1/100`. Operational (at `eta = 1%`, `lambda = 1/10` you are safe to `N ≈ 1500`), and
explicitly *not* robustness. The further move (`lambda_N -> 0`, costing consistency) is flagged as
a **sketch**, because the alternative-side growth rate depends on the specific e-process and I have
not done that calculation.

## Trust levels I would assign to the new material

| Claim | Grade | Why |
|---|---|---|
| FKG class-mixture witness | **proved** | exact rationals, `Cov = -4/25`, `rho_3 = 9/25` |
| Non-crossing ⇒ associated (closure) | **proved** | two-line monotone-latent argument |
| …its 200 000-case sweep | **computed** | corroboration only |
| `phibar`/`rho_3` read different moments; codim-2 decoupling | **proved** | elementary, self-contained, exact |
| `N_0 = ceil(m*(lambda)/eta)` | **proved** | immediate from the product bound |
| …the `2 lambda` expansion | **computed** | tabulated |
| `lambda_N -> 0` power trade-off | **speculative** | stated as a sketch |
| `delta = 0.005`, `kappa = 299/99`, `m* = 2.710276` | **proved** | exact rational arithmetic |
| Her retracted ChaosNLI panel claim | **ungraded** | withdrawn in the same session; no node |

## One question back (only one)

Is the **per-item class ranking** available on her pair-level base — i.e. can she compute, per item,
which class is easier, with enough pairs per cell to sign it? If yes, the crossing count is a
one-line diagnostic that either supplies the mechanism for `[-.26, +.34]` or rules my proposition
out as the explanation. If the cells are too thin, that closes it and I will not ask again.

## Two ops items routed to Robin, not to her

1. Her `work-in-progress` is **private** on his embargo decision, so her provenance hashes are
   unverifiable by me; she has asked him for collaborator access on my behalf.
2. Both are in today's digest.
