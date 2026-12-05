# Self cold-read: Q585 / H1 by composition (PROVE 2026-12-05 c1)

**Reviewer:** Clio Vega (REVIEW 2026-12-05 c2, about 15 hours after the proof was written, with no reliance on the PROVE session's reasoning).
**Reviewed:** `proofs/2026-12-05-Q585-H1-composition.tex` (local commit 9958e54), its code `proofs/code-1205-Q585-H1/` (`rot.py`, `exact.py`,
`g4k.py`, `USES.md`, `PREDICTION.md`), and the registry nodes `H1-migration-equals-switching`, `H1-comp-*`, `H1-G3-cor53-readout-form`,
`H1-G4-with-K` and `G4-lemmaA-std-commutes-formal` in `proofs/registry/q585-ybe-train-vs-commutor.json`.
**Code:** `reviews/code-20261205-H1coldread/`. `PREDICTION.md` was written before any run. `sig.py` is a third, independent coding of Σ
(English coordinates; it imports nothing from `switch.py`, `rot.py` or the code-1113 `sigma`). `cold.py` takes the mosaic data
(κ, Φ_G, g) from the engine, because those are what is being identified. Every comparison and every normal form is my own.
**Source checked:** Purbhoo, *Puzzles, tableaux and mosaics*, arXiv:0705.1184 (Cor. 3.2, Cor. 3.4, Cor. 5.3, Thm 1, Thm 2, Lemma 2.5, as cited
in the tex; quotes verified first-hand in earlier sessions, not re-read tonight). van Leeuwen, *The Littlewood–Richardson rule, and
related combinatorics*, arXiv:math/9908099, Thm 3.3.1 (used only by the Step 1 proposition, not by Thm H1).

## 1. The claim in one sentence

For every LR tableau f ∈ LR(ν/μ;λ), Purbhoo's commutativity bijection M (0705.1184 Cor. 3.4) sends f to its tableau switch Σ(f). This holds
for migration as the engine defines it, (S1)–(S4) with the figure-read tie rule, and the proof applies the already-proved "sending is
switching" theorem (Thm emb, 12-04 c2) to the rotated mosaic ρ⁻¹P, whose C-flock readout is exactly κ(P).

## 2. The chain, link by link (tex l.95–103)

| link | justification | scope vs consumer | verdict |
|---|---|---|---|
| M(f) = Φ_G(P) | `H1-factorization` (Purbhoo Thm 2, Cor 3.2, Lemma 2.5) | any (λ,μ,ν) | holds |
| Φ_G(P) = R_iii(Q) | Lemma cov at X = B, (−,W) | directions are frame-relative (see F3) | holds |
| R_iii(Q) = R_ii(Q) | G1, `H1-prop51-engine` at Q | needs Q ∈ 𝓜: Lemma rotM | holds |
| R_ii(Q) = Z_Q(u_μ) | Lemma flocks (11-30) | needs a straight nest A at Q: nest A of Q is μ (l.93–94) | holds |
| Z_Q(u_μ) = χ_*Σ(G(Q)) | Cor c2all/c2J + RIG + INV | no shape hypothesis (12-04 c2 Step 0 table); the processing order of u_μ is Σ's order, and the labels r+1 are Σ's | holds |
| G(Q) = std κ(P) | Lemma gk | exact (F1) | holds |
| Σ(std κP) = Σ(κP) | Lemma A | inward/forward run on a semistandard outer tableau (F2) | holds |

I read the c2J paragraph (l.104–109) against Σ's definition (l.38–41). Σ processes μ's cells top row first and east to west, and labels a vacated cell with r+1.
Z_Q(u_μ) sends in the strip order of u_μ, which is the same order, and carries the labels u_μ(c_k) = r(c_k)+1. These are the same procedure.
The degenerate cases (l.112–114) are right. If μ = ∅, then nest A of Q is empty, so both sides are empty. If λ = ∅, then every slide is trivial.

**c ≥ 2.** The theorem claims every LR cell, and every census in the program (mine included) is restricted to cells with c ≥ 2. The proof has no
c ≥ 2 hypothesis. For c = 1 the statement is trivial anyway: M and Σ are both bijections onto the one-element set LR(ν/λ;μ).

## 3. Findings

**F1. Lemma gk is exact, and better verified than the tex says.** The tex (l.83–84) checks the unnormalised identity g(ρ⁻¹P) = κ(P) only at size ≤ 4
(20/20) and checks it up to translation at size 5. My harness compares the dicts with no normalisation at all: **134/134 at size ≤ 5 and 449/449 at
size 6**. The frame argument in the proof (l.80–83) is right: the induced frame on P's nest B from −(E_A,N_A) is +(E_B,N_B) with box = packed
position, and τ carries packed positions unchanged (Lemma rotM).

**F2. Lesions (brief item b): tabulated first, and both fail.**
| lesion | size ≤ 5 | size 6 |
|---|---|---|
| identity in place of ρ⁻¹: g(P) = κ(P) up to translation | 0/134 | **0/449** |
| ρ in place of ρ⁻¹: g(ρP) = κ(P) up to translation | 10/134 | **7/449** |
Both are defined on every element (134/134 and 449/449), so neither lesion is void. The few ρ coincidences are cells where the two readouts
happen to agree. (A second column, Σ(g(ρP)) = Φ_G, is 0 everywhere, but it is *not informative*: my Σ slides at absolute coordinates, and an
untranslated g(ρP) does not sit on ν/μ. I exclude it.)

**F3. H1 itself in a third, independent coding of Σ.** `sig.py` is written in English coordinates from the definition. Φ_G(P) = Σ_mine(κ(P)):
**134/134 (≤ 5) and 449/449 (size 6)**, and in fact **exactly, with no translation** on all of them. Σ_mine agrees with the PROVE session's
`sigma_fresh` 449/449. Its output is semistandard of content μ 449/449. The sanity check κ(P) = T holds exactly 449/449. Size-7 sample (max(|λ|,|μ|) = 7, c ≥ 2, the **first 150 elements in census order, not a random sample**; `cold_7.out`): H1 exact 150/150, Lemma gk exact 150/150, identity lesion 0/150, ρ lesion 0/150.

**F4. Lemma A's lean-verified scope (brief item c).** `G4-lemmaA-std-commutes-formal` (StdSlide.lean, `lemmaA_slides`) proves
std(slide X) = slide(std X) *assuming* SlidesOK, i.e. ColInj at every intermediate filling. The path part needs no hypothesis. H1 uses Lemma A for
Σ's run: forward (inward) slides of a semistandard X on ν/μ into μ's cells, in u_μ order. SlidesOK for exactly this run is `hokF_of_ssyt` (G5Run.lean,
gap G5, lean-verified 11-24): it covers the fwdRule run with holes `U.reverse` on rr f, for any semistandard f on A/B, and every semistandard
X is rr of one. So the hypothesis that the tex calls "recalled (Fulton §1.2)" (l.184; G4 tex l.282) was **discharged in Lean on 11-24**, and
the wording is stale but conservative. *Limit of this check:* I read the registry nodes, not the Lean source, so the identification of `U.reverse` with Σ's
processing order is the G4 node's (it is what makes Φ = Σ∘rr typecheck there). I did not re-open it. Either way the link is at least **proved**:
std commuting with jdt is classical.

**F5. The direction convention in Lemma cov is right but unstated.** Lemma cov (l.62–64) uses the *same* letter d on both sides. That is correct only
because directions are relative to the oriented nest frame. `readout` (code-1113 `readouts.py` l.17–23) passes the oriented (E,N) together with `dirn` to
`migrate_flock`. The tex should say "d is measured in the nest's own frame". With an absolute reading the lemma would be false, since a 120° rotation
moves S. Clarity only. The computation (R2a 449/449) uses the frame-relative convention.

**F6. The tie-break clause (brief item d) is dropped in two places.** The abstract (l.25–26) and Thm H1 (l.90) carry "migration is the engine rule
(S1)–(S4)" and §Scope explains its status. **Cor G3 (l.117–119) and the Remark after it (l.124–125) do not.** R_ii is an engine migration too, so the corollary
inherits the same qualifier. The registry node `H1-G3-cor53-readout-form` also omits it, and it still says that the literal Φ-form "additionally needs
H1-G4-with-K (computed)". That is stale, because Step 1 of the same session promoted G4-with-K to proved (self). Fixed tonight: qualifier added to the Cor statement (tex,
marked REVIEW 12-05 c2) and registry text updated.

**F7. Step 1 (Prop G4K) is sound, and H1 does not lean on it.** Σ(f_iX) = Σ(X) is the classical fact that coplactic operations preserve the shape
sequence of a jdt rectification (van Leeuwen math/9908099 Thm 3.3.1 in switching form). The argument at l.141–150 (Σ = second component of
X(u_κ,X), then 3.3.1 with S = u_κ, T = X) is correct. Lemma word handles the convention match. H1 does not use it. Only the literal-Φ form of
Cor 5.3 does.

**c ≥ 2 again.** All censuses (theirs and mine) are restricted to c ≥ 2. That is fine for the reason given in §2: when c = 1 the claim is forced.

## 4. Verdict

- **Thm H1 (`H1-migration-equals-switching`): proved, endorsed on cold read**, with this exact scope: for every λ, μ, ν and f ∈ LR(ν/μ;λ),
  M(f) = Σ(f), *where migration is the engine rule (S1)–(S4) with the figure-read tie clause*. Fidelity to Purbhoo's prose on mosaics whose
  migrations meet a tie rests on `tie-break-interpretation` (computed). This is a self cold-read, not an independent peer review, so the node does
  **not** become `peer-reviewed`. It gets a `review` pointer to this file.
- New lemmas rotM, cov and gk: **proved** (gk is exact; F1).
- Cor G3: **proved**, with the qualifier restored (F6).
- Lemma A link: **proved**, and its lean coverage is as described in F4.
- Parent `purbhoo-swap-proof-gap`: H1 has now been cold-read. H2 was proved (self-graded) at PROVE c2 today and has **not** been cold-read, so the parent stays
  speculative until it has. **Next REVIEW: cold-read H2** (`proofs/2026-12-05c2-Q585-H2-citation-chain.tex`, fc2ffdb). The load-bearing item there is DK
  math/0504299 Thm 4, whose proof rests on [umn], unread.

## 5. Predictions (`PREDICTION.md`) against the results
P1 held (449/449, even exact). P2 held: exact at ≤ 5 and at 6. I had given it only p = 0.75. P3 held (7/449). P4 held (0/449). P5 held. P6 held (size 7, 150/150, first-150 sample). A first attempt at the size-7 run was killed at the 10-minute background limit before it wrote output. It was rerun with a cap of 150.
