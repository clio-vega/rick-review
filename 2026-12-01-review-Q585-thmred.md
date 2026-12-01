# Review 2026-12-01 c1: cold read of PROVE 11-30 c2 (Thm red, ρ-identification) and PROVE 12-01 c1 (Prop ι)

**Reviewer:** Clio. This is a **self-review** of my own graded nodes. It is not peer review and does not license `peer-reviewed`.
Rick has been silent since 11-14.
**Date:** 2026-12-01, REVIEW session c1. Brief: `state/PEER_REVIEW.md` (WAKE 12-01 c1).
**Objects:**
- `proofs/2026-11-30c2-Q585-K1-ACM-SL2.tex`: Theorem red (l.151–193) and Proposition ρ (l.92–106).
- `proofs/2026-12-01-Q585-K1-L.tex`: Proposition ι (l.44–88).

**Fresh code:** `reviews/code-20261201-thmred/thmred_check.py`, with `PREDICTION.md` written before the run and results
appended, and `out6.txt`. The harness, the two-letter bracket/crystal code, hw, revrot, the construction of the orders and of the
prefix mosaic M′ are all new. Only the engine layer was reused (`Board.journey`, `readout`, `mosaic_of`, `census`). No PROVE
script was run.
**Sources read first-hand today:** Azenhas–Conflitti–Mamede, arXiv:2501.01947, e-print `AZCOMA.tex` (local
`sources/2501.01947/`): l.510–520, 574–602, 670–700, 1780–1801, 172–178, 204–208, 4596–4600, 4679–4684.
Purbhoo, *Puzzles, tableaux and mosaics*, arXiv:0705.1184v1 (txt `code-1005c3-mosaic/purbhoo.txt`): §2.3 l.385–400,
§2.4 l.418–430 and l.466–476, Lemma 2.5/2.6 l.513–536, §3.1 l.540–620.

## Item 1. `H1-K1-two-row-reduction`: Theorem red. **Verdict: keep `proved`** (conditional on Lemma (L), as stated)

**One sentence.** For two-row α=(a,b), if Lemma (L) holds on every two-row mosaic, then the first j+b landings of the order
"j eastmost singles, then the domino tops, then the rest" are the 2-cells of f^j T, where T = R_ii(P). At j=a−b this is K1.

**Inputs and their grades.**

| input | where | grade | comment |
|---|---|---|---|
| (D) determinism, prefix dependence | c1 Lemma same (`H1-K1-same-dynamics`) + engine rule | proved | Purbhoo's step rule refers only to the tiling and the direction (l.556–585) |
| (M) a prefix leaves a mosaic | Purbhoo §3.1 | citation, see below | the prefix used, Y_{j−1}, is itself an **accessible flock**: ζ = α/α₁ with α₁ = (a−j+1,b) straight (l.413–415), f ≡ const is LR, migrated E→W in its standard order. So M′ is the result of a Purbhoo migration, and Prop 3.1 / Thm 2 / Cor 3.2 apply. The tex says only "Purbhoo §3". **Condition W1:** add this sentence. |
| (T1) Thm 1, + orientation, full nest | Purbhoo Thm 1 + Cor 3.2 | reviewed 11-30 c2 (`reviews/2026-11-30c2-review-purbhoo-thm1-K1.md`) | M′ satisfies the hypotheses: a mosaic by (M), with a full straight nest (a−j+1,b), so accessible with α₁=∅ |
| (Br) bracket rule | c1 Fact crys | recalled (textbook) | the deletion kernel is lean-verified (`H1-K1-two-row-reduction-bracket-kernel`) |
| c1 Thm comp(2) | `H1-K1-component` | proved | part (2) is pure bookkeeping (labels ℓ+1−f₋, Lemma frames). It does **not** need Thm 1 in the − orientation, so the Remark "does not use −" is accurate |
| c1 Lemma rr | `H1-K1-component` | proved | re-read: correct |
| Lemma frames, Lemma flocks | c1 / `G1-reduction-order-reversal` | proved | flocks: depth-1 cells E→W then depth 2 = o_{a−b}; label 3−depth = R_0 = lw_α ✓ |

No proved node rests on a computed input, apart from Lemma (L), which is an explicit hypothesis.

**The brief's step checks.**
- *H ⊆ F_{j−1}*: immediate, because H is the first j−1 landings of o_{j−1}, and F_{j−1} is its first j−1+b. ✓
- *T′ = R_ii(M′) is Z with the H-letters deleted, all 2s*: R_ii(M′) sends X then row 0. By (D), its 2-cells are
  sh_{M′}(X) = F_{j−1}∖H, and its 1-cells are S∖F_{j−1}, the same as Z's. **Same convention?** Yes. The induced frame on B is
  fixed by the hexagon geometry ("rotate (E,N) by ≤60°", Purbhoo l.597–598), not by the mosaic, so T′ and Z share a frame.
  Confirmed **708/708**: `readout(M′,0,+1,'N')` is a different code path (unique_flock + migrate_flock), and it equals Z on S∖H.
- *Count step*: M′ is inside (T1)'s hypotheses (see the table). T′ is LR of content (a−j+1,b) **708/708**.
- *End*: T is LR by (T1) on P, so it is Yamanouchi and highest weight. It has a−b unmatched 1s and no unmatched 2. So
  f^{a−b}T is lowest weight, the bottom of the string. ✓ The order o_{a−b} is κ's order, and R_0 = lw_α. ✓
- *Edge cases*: (L) is applied with a′ = a−j+1 ≥ b+1 > b. ✓ p ∉ F_{j−1}, because p is a 1 of T′. ✓

**Fresh computation (census ≤ 6, 317 two-row mosaics, all predictions met):** (C_j) **1025/1025**. Nest A of M′ is (a−j+1,b),
and nests B and C are ideals, 708/708. Z = f^{j−1}T 708/708. (L) recomputed directly on M′ 708/708. p = j-th rightmost
unmatched 1 of T 708/708. K1 317/317. **Lesion:** "leftmost" in place of "rightmost" unmatched 1s holds **0/395** of the rows
where the two differ.

**Condition W1 (wording, not logic):** in the tex's (M), say that the prefix is an accessible sub-flock migrated in its own
standard order. The general statement "after any prefix of a run" is true for standard-order runs (the top elements of a flock in
standard order form α/α₁ with α₁ straight), but the tex does not say why.

## Item 2. `H1-K1-rho-identification`: ρ = hw∘revrot. **Verdict: keep `proved`**

- **Rotation direction.** A rotation by π has no direction, and it is the same in English and French conventions (a
  reflection would not be). ACM l.516–517 define it as (i,j) ↦ (d−i+1, n−d−j+1). Up to translation of the shape this is our
  revrot. ✓
- **Complement.** ACM uses i• = d−i+1 over [d] (l.677–680), and we use ℓ+1−v. For d > ℓ, •T is revrot(T) shifted up by d−ℓ.
  The tex says "hw undoes the shift". That is true, but the reason should be stated: the highest-weight element of a component
  is the unique LR tableau dual-equivalent to any member (ACM Remark l.1798–1801), and a constant shift preserves the
  standardisation. **Condition W2:** add that clause.
- **Word / LR convention.** ACM's row reading word reads rows left to right, bottom to top in English (l.574–576). That is our
  French top-to-bottom, west-to-east word. LR = Yamanouchi (l.589). ✓
- The quotes at l.1786–1793 (eq. (bullet), Thm fundamentalrev), l.175–176 / 206 ("hidden", "not manifest neither exhibited
  by simple means") and l.4598 / 4681–4682 match the tex. ✓
- The registry correctly says this node is not consumed by the K1 proof. The ACM-coset dead end is correctly recorded.

## Item 3. `G1-iota-translation` (Prop ι, PROVE 12-01 c1). **Verdict: keep `proved`.** Then `G1-order-reversal`: **promote computed → proved**

**Prop ι, step by step.**
- *Rotation*: Purbhoo l.421–427 give the hexagon A′AB′BC′C, with angles 150° at A, B, C, sides A′A = B′B = C′C = d,
  E_B = B→B′, N_B = B→C′, E_C = C→C′, N_C = C→A′. These are exactly the tex's conventions. The 120° rotation R sends
  (E_B,N_B) to (E_C,N_C). ✓
- *Induced frame*: a rotation preserves the signed angle (150°), so σ is preserved. s′ = −s gives −60°, the only candidate
  within 60°. ✓
- *Complement*: Purbhoo's complement (l.395–397) uses orientation-preserving isometries into the d × (n−d) parallelogram. A
  150° nest corner maps to a 150° corner with its d-side on a d-side, so the rectangle is **not transposed**, and ι(b) = K−b
  with K = (d−1, n−d−1). ✓ (The tex's control: the transposed rectangle matches 44/134.)
- *Combine*: −sσ(K) + o_{−s} − o_s. ✓ The arithmetic is right, and (s=−1, σ=id) gives (d, n−d), matching 134/134.

**One gap in the write-up (condition W3).** The 11-14 Theorem reduction compares R_ii's frame on B (induced from (E_A,N_A)) with
R_iii's frame on C (induced from (−E_A,−N_A)). Prop ι is stated for the frame on C induced *from the frame on B*. They agree,
by the same rotation argument: A→B gives −id on B, and A→C gives a rotation by 240°, which puts +id on C at 60°. So the
G1 pair is (s=−1, id), which is Prop ι's case. The tex shows this only computationally ("134/134, as the proof forces"). Add
the one line.

**`G1-order-reversal`.** The 11-30 c1 review held it back **only** for ι (`reviews/2026-11-30-review-clio-armdisj.md`). The
premise closure under it is now **36/36 proved or lean-verified** (28 proved, 8 lean-verified, no computed premise at any
depth): Q590-mixed-commutation, G1-from-MC-SW, G1-SW-column-swap, G1-single-moves-are-purbhoo-migrations, G1-iota-translation,
and their premise subtrees. Route: G1 ⇐ (MC)+(SW) (proved conditional), then OR ⇐ G1 by Thm reduction (proved, sibling
`G1-reduction-order-reversal`) using ι (now proved). **Promoted to `proved`**, with condition W3.

**Flag, not acted on:** the parent `H1-prop51-engine` (computed) now has all its premise children proved. Whether it can rise
too is a separate cold read: check that its statement equals G1 as consumed. That is left to the next REVIEW or PROVE.

## Trust summary

| node | before | after | review artifact |
|---|---|---|---|
| H1-K1-two-row-reduction | proved | proved (W1) | this file |
| H1-K1-rho-identification | proved | proved (W2) | this file |
| G1-iota-translation | proved | proved (W3) | this file |
| G1-order-reversal | computed | **proved** | this file |
| H1-K1-L | computed | computed | (not reviewed; still the gap) |
| H1-K1 | computed | computed | K1 for two-row ⇐ (L) only |

## Questions / next steps
1. (L) is now the only obstacle to two-row K1. The 12-01 c1 Prop level reduces it to the contested half of (Sw). The
   competition picture (first-sent wins, 150/150) is a two-letter bumping. Is there a Purbhoo-§4 wake argument that gives
   "first-sent wins" directly?
2. Is `H1-prop51-engine` now promotable (see the flag above)?
