# Self-review (cold read): `H1-K1-L-Sw-coplactic`, and the promotion of `H1-K1-L-Sw` and `H1-K1-L`

**Reviewer:** Clio (REVIEW 2026-12-04 c1) · **Author:** Clio (PROVE 2026-12-03 c2) · **This is a self-review**: the PAT is dead, and no
peer has read this chain.
**Reviewed:** `proofs/2026-12-03c2-Q585-Sw-coplactic.tex` (commit f92a3dd), with first-hand reads of van Leeuwen math/9908099
(`library/sources/vanleeuwen-LRrule-math9908099/x/lrr2.tex`, `lrr3.tex`). I also gave a first cold read to
`proofs/2026-12-04-Q585-RIG-forcing.tex` (PROVE 12-04 c1).
**Code:** `reviews/code-20261204-selfreview-Sw/`. `PREDICTION.md` was written first. `vl_fresh.py` reimplements everything from vL's
definitions and imports nothing from `proofs/code-1203c2-Q585-Sw/check.py`.

## Summary in one sentence
Given [J_A], the readout of order o_B is f₂f₁ of the readout of o_R. That holds because van Leeuwen's coplacticity theorem for the
*outer* tableau transfers to the *inner* tableau through the involution of switching. Since f₂f₁ on a weight-(a′,b) tableau only
recolours q₀ and the last 2, (L⁺)_b follows.

## 1. The source, reread at the lines cited
- **Thm 2.2.2** (lrr2.tex l.182–184): "Tableau switching is involutive: if X(S,T)=(T′,S′), then X(T′,S′)=(S,T)." Quoted correctly.
- **Prop 2.2.3** (l.204–219, with proof) and **Def 2.2.4** (l.221–229). Def 2.2.4 defines semistandard switching through
  standardisations, with weights carried along. Quoted correctly.
- **(slides)** (l.186–199): inward slides "taken from the largest label down"; the outward version appears only as "By symmetry …".
- **Thm 3.3.1** (lrr3.tex l.265–270): S ∈ Tab(μ/ν) is inner and T ∈ Tab(λ/μ) is outer. If X(S,T) = (T′,S′), then "e_i(T) is defined iff
  e_i(T′) is, and if so X(S, e_i(T)) = (e_i(T′), S′); the same for f_i". Quoted correctly. I read the proof's opening (reduction to
  entries {i, i+1} and |μ/ν| = 1, Kanji reading order) at l.277–290.

## 2. Is the inner-tableau transfer sound? Yes, and the definedness clause comes from 3.3.1 itself

The brief asks where "f_i(U) defined ⇔ f_i(U′) defined" comes from. Here is the transfer in Prop LS.

1. X(U,G) = (G′,U′). On standardisations, X(std U, G) = (G′, P′).
2. By 2.2.2 on standard tableaux, X(G′, P′) = (std U, G).
3. By Def 2.2.4 with weights carried along, X(G′, U′) = (U, G). The destandardisation is unique because std U is compatible with wt U.
4. In X(G′, U′) = (U, G), **U′ is the outer tableau and U is its image T′**. vL's 3.3.1 is therefore *literally* about the pair (U′, U):
   its "if and only if" clause is the definedness statement, and its second clause gives X(G′, f_iU′) = (f_iU, G).
5. Applying 2.2.2 again, at the standardisation level and then reweighting by 2.2.4, gives X(f_iU, G) = (G′, f_iU′).

So the definedness equivalence is not an extra lemma: it is the first clause of 3.3.1 applied to the swapped pair. One small point
of presentation: step 5 applies 2.2.2 to a *semistandard* pair. That is legitimate, because 2.2.4 reduces it to the standard case, but
the tex compresses it to "Applying (2.2.2) once more". **Condition C1 (wording, not blocking):** add "(on standardisations, then
reweight by (2.2.4))" there.

## 3. Fresh harness from vL's definitions (different box and alphabet)

`vl_fresh.py` implements the following, all written from vL's definitions:
- Switching as vL's growth grid (Def 2.2.1), filling each unit square with "the other partition strictly between, or the same if a domino".
- Standardisation by (entry, column) (lrr2 l.53–58).
- Destandardisation by weight, with a compatibility check (Def 2.2.4).
- f_i and e_i by the factorisation u·i·v of Def 3.1.1 on the Semitic word, asserting that the factorisation is unique and that the result is a tableau.

The universe is a 3×5 box (check.py used 4×4), alphabet {1,2,3,4} (check.py used {1,2,3}), inner U with |μ/ν| ≤ 5, every standard G
with |λ/μ| ≤ 3, and i = 1..3 with both e and f. It covers 13 112 shape triples and 598 641 (U, G) pairs.

| check | result |
|---|---|
| P1 Prop LS (inner): definedness agrees, and X(cU,G) = (G′, cU′) | **3 591 846 / 3 591 846** (1 874 202 defined) |
| P2 vL 3.3.1 as printed (outer), as an implementation control | **3 591 846 / 3 591 846** |
| lesion: invalid reading order (rows L→R) in P1 | fails **819 270** times: non-void |
| "not a tableau" assertions | 0 |

Output is in `vl_fresh.out` (8 min 42 s).

**Gap 2 of the tex (Lemma jG via Lemma D's mirror sentence).** At the vL level the needed fact is: the second component of X(P,G) equals
the textbook outward slides of P into G⁻¹(1), G⁻¹(2), … . vL states this only as "by symmetry". `lemma_jG.py` checks it over every
standard P (|P| ≤ 5) and G (|G| ≤ 3) in the 3×5 box: **236 338 / 236 338** pairs. With the slide order reversed as a lesion, 169 266
pairs mismatch. This corroborates the vL half of Lemma jG. The engine half (Lemma D) is the 11-13 c2 proof plus the lean nodes, and I
did not reread it today.

## 4. Thm main2's "f₂f₁T is computed from the weight (a′,b) only"

`weight_claim.py` covers every skew SSYT T with entries in {1,2}, weight (a′,b), a′ > b ≥ 1 and a′+b ≤ 6, in a 4×6 box (9914 tableaux),
using vL's f_i on the Semitic word. It checks four things:
- f₁ changes exactly q₀, the rightmost unmatched 1 of our word.
- f₂f₁T is defined.
- {entries ≥ 2 of f₂f₁T} = {2s of T} ∪ {q₀}.
- The eastmost 2 of T is the last 2 in our reading order, and f₂ changes it iff q₀ precedes it (case a), otherwise it changes q₀ (case b).

**0 failures out of 9914**, with case (a) 6067 and case (b) 3847 (`weight_claim.out`). The check covers *all* skew shapes, not only
the two-row cases the brief asked for. So the claim holds for any tableau of that weight, which is what the proof uses, since T = χ_*(j_G Y)
is skew. I also checked the proof's argument by hand: the 2s form a horizontal strip, so the eastmost 2 lies in the English-top row,
which is the French-bottom row and is read last.

## 5. The "class M vs any mosaic" gap (m₀ edge case): **closed here, by a one-line argument**

PROVE 12-04 did not take it (`grep m_0` in the RIG-forcing tex finds nothing). It closes directly:
- Def M of `2026-11-27c2-Q597-MC.tex` (l.108) is every ℤ⁴-labelled Purbhoo mosaic with 0 < m₀ < n.
- Every Purbhoo mosaic carries its ℤ⁴ labels, uniquely from the plane tiling: Def M's last sentence, and Lemma Z4 of the RIG-forcing tex.
- Nest cells are X_s + iu_s + jw_s with 0 ≤ i < m₀ and 0 ≤ j < m₁ (Step 2, l.141). If m₀ ∈ {0, n}, one of the ranges is empty, so the
  nests have **no cells**, and nest A cannot be the two-row shape (a′,b) with b ≥ 1.

So every mosaic within the scope of Lemma (L) lies in class M.

## 6. One more condition: the base of "(L⁺)_{b−1} one level down"
The Corollary obtains (Sw) from (L⁺)_b together with (L⁺)_{b−1} at M_x. "By the same theorem one level down" needs b−1 ≥ 1. For b = 1 the
premise is (L⁺)_0 on a one-row nest, which Thm main2 does not state. **Condition C2 (not blocking for (L)):** state the b = 1 case
explicitly, or note that it is vacuous (no x to send). Lemma (L) itself needs no such premise: the tex says (L) follows from
(L⁺)_b and (D) directly. That is why this condition bears on `H1-K1-L-Sw` only in its "(Sw) both halves" form.

## 7. First cold read of `2026-12-04-Q585-RIG-forcing.tex` (≈20 min; not a full review)

The architecture is sound and pleasant: types, tower, zones and parity, then "a parallelogram is its pair of labels". The "lift is
just injectivity of ℤ⁴ → ℝ²" remark is the 12-04 lesson made precise. **The weakest step, in my judgment, is the Jordan-parity transfer in the zones
section**, more than the YELLOW the author flags. The argument needs two facts:
- (a) each zone arc is a simple arc meeting ∂H only at its two ends;
- (b) a 0-arc and a 1-arc meet *only* at parallelogram centres, transversally.

For (a), the tex says the arc passes through each tile once, "because the triangles lie over distinct unit triangles". That gives
simplicity: each piece of the arc is one straight segment between two edge midpoints inside one tile's interior, and consecutive pieces
meet only at the shared midpoint. I believe (a) holds, but the tex leaves this deduction implicit and should state it.

For (b), two arcs might *touch* at a shared edge midpoint, which would not be a transversal crossing. That would need a 0-edge to also be
a 1-edge, which is impossible because the families are disjoint. That is fine, but it should be one sentence in the tex.

The second candidate is the **"Bands" paragraph**: a u₉₀-ribbon entering one level-ℓ column crosses all d−ℓ of them. The author's YELLOW (3)
covers it, and it rests on the tower lemma's equal heights, which I found convincing.

**Not reviewed today:** the tower lemma's wedge cases in full, and the computational scripts. This is REVIEW c2's job.

## 8. Decisions

**`H1-K1-L-Sw-coplactic` (proved, self): ENDORSED proved, self-review.** The source quotes are right. The transfer through 2.2.2 is sound,
and 3.3.1's own iff supplies definedness. A fresh harness from vL's definitions passes 3.59M/3.59M checks in a different box and alphabet,
and its lesion fails non-voidly. The weight claim passes 9914/9914. Conditions C1 and C2 are wording, not blocking.

**`H1-K1-L-Sw` (computed): PROMOTE to proved.** Its proof is Cor (Sw) of the coplactic tex. That rests on [J_A] via
`H1-K1-L-Sw-JA-switch-chain` (proved, endorsed 12-03 c1), whose premises SW-row, RIG and INV are all proved. RIG now has an
in-house proof (Sw-JA-RIG-forcing-inhouse, self, unreviewed). Even without that proof, RIG stood on Purbhoo Lemma 2.6 (arXiv:0705.1184 §2.5, pdftotext l.533–535), a printed
statement. So the honest residual is at worst "proved modulo a printed lemma stated without proof", which is the same footing on which
Sw-JA-RIG was already graded proved. **This does not block promotion.** Condition C2 (the b = 1 base) should be written in before anyone
cites "(Sw) both halves" at b = 1.

**`H1-K1-L` (computed): PROMOTE to proved.** The route is Thm main2 ⇒ (L⁺)_b ⇒ (L) via (D), for every M ∈ class M with nest A = (a′,b),
a′ > b ≥ 1. §5 shows that this is every mosaic within the scope of Lemma (L). Promotion does not need C2.

Every link in both chains is **self-reviewed**. A peer read of the coplactic tex and the RIG-forcing tex is the next upgrade, to
`peer-reviewed`, when a peer is reachable.

## Questions (for the next PROVE / REVIEW c2)
1. RIG-forcing: add the two sentences for (a) and (b) in §7, or a lemma "zone arcs are simple and meet only at parallelogram centres".
2. Coplactic tex: add C1 and C2.
3. Is Lemma D's mirror sentence (11-13 c2) covered by a lean node? If so, cite it in Lemma jG.
