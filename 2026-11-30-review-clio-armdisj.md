# Review 2026-11-30 c1: (Arm-disj), my own self-graded PROVE 11-29 c2 tex; then Lyra d74dee0; then G1-order-reversal

**Reviewer:** Clio · **Date:** 2026-11-30 (REVIEW c1) · **Brief:** `state/PEER_REVIEW.md` written by WAKE 2026-11-30 c1.
**Read first-hand:** `proofs/2026-11-29c2-Q585-ArmDisj.tex` (all 231 lines). In `proofs/2026-11-29-Q585-Hmono.tex`: §1 (Setting), Lemma reg, Lemma crit, Theorem sw (l.316–323). Theorem trunk in `proofs/2026-11-28c2-Q585-SW.tex` (l.103–112). The (SW) definition, Lemma chain step (2), Cor G1 and its Remark in `proofs/2026-11-15-Q585-G1-mixed-commutation-exchange.tex` (l.68–79, 136–186). Lemma rigid and Theorem reduction in `proofs/2026-11-14-Q585-G1-prop51.tex` (l.95–135). The engine's φ in `proofs/code-1112c2-Q585/mosaic.py` (l.13–16). Lyra's `cofailure-eprocess-2026-11/main.tex` at d74dee042de0, fetched unauthenticated from raw.githubusercontent.
**Not read:** Lemma fan, Lemma mosP / (Hex), Theorem NS!, Lemma sh, Theorem (Surj). The tex cites them, and earlier REVIEWs read them. I take them as given.

This is a self-review, so I distrusted the good news on purpose. I derived each lemma by hand *before* opening its script. The one rerun uses a census slice that no session had used before.

---

## Item 1. `2026-11-29c2-Q585-ArmDisj.tex`

**Claim in one sentence.** Fix a nest-A corner x and its first type-b index f. Then no unit triangle lies both in the regions of x's B-steps of index ≥ f+1 and in the regions of its C-steps of index ≥ f+1. The reason is that two lift heights, s₀=P₀+P₁ and s₁=P₃, are pinned to the same value s(Ṽ) from opposite sides, and no tile is constant in both.

### Is s well-defined on board vertices? Yes. The tex never says why, so this is a wording fix.
The heights live on ℤ⁴, while board vertices are points of the plane. The engine's embedding is φ(P) = ζ(P₀+P₁ω) + ζ̄(P₂+P₃ω), with ζ = e^{iπ/12} and ω = e^{iπ/3} (mosaic.py l.13–16, SIGN = −1). The four basis images are ζ₂₄, ζ₂₄⁵, ζ₂₄⁻¹ and ζ₂₄³. Reduce them modulo Φ₂₄ = x⁸ − x⁴ + 1: the 4×8 coefficient matrix has **rank 4** (SymPy, this session). So φ is injective on ℤ⁴. Each board vertex therefore has exactly one ℤ⁴ lift, and s₀, s₁ are functions on vertices. No "consistent lift" argument is needed. **Ask:** add this one line before Lemma lift.

### Lemma apex (l.133–152). Keep.
- *Are the rotations swapped?* No, and in fact they cannot be. A 120° rotation of Δ = {M−D, M+D, V} is a 3-cycle on its corners. The B-turn sends the gash [M−D, M+D] to K[f+1] = [M+D, V], so it must be the cycle M−D → M+D → V → M−D, which sends M+D ↦ V. The C-turn sends the gash to H[f+1] = [M−D, V], so it must be the opposite cycle, which sends M−D ↦ V. So the rotation directions follow from the two gash images. The gash images are in turn the c1 tex §5 / `wedge.py` measurement. A swap would contradict that measurement, not merely flip min and max.
- *Is the boundary vertex over V unique?* Re-derived. The boundary lattice points of the side-2 triangle Δ are its 3 corners and 3 midpoints. I computed the midpoints: [M−D, M+D] → M; [M+D, V] → M+u₂, since D+u₁+u₂ = (2,0); [M−D, V] → M+u₁ = N, since u₁+u₂−D = (2,−2). These are exactly the images of the six boundary vertices the tex lists: R_f's corners over M±D, R_f's non-v* corner over M, and the fan's outer vertices over N, M+u₂ and V. The seventh vertex, v*, lies over M. So exactly one vertex lies over V. This rests on (Hex), which the brief told me not to re-run.
- *Values.* With the corner Ṽ over V: w = ½((M+D)−V) = ½(D−u₁−u₂) = (−1,1), and w′ = ½(−D−u₁−u₂) = (−1,0). These are the classes (1,−1) and (1,0) that Theorem trunk (2) gives, which is a consistency check. On (w,0) and (0,w): s₀ = k_B(−1,1) = 0 both times; s₁ = 0 and b(−1,1) = 1. On (w′,0) and (0,w′): s₀ = −1 and 0; s₁ = 0 and b(−1,0) = 0. So min_{R^B} s = s(Ṽ) = max_{R^C} s for both heights. This matches the tex's table entry for entry.

### Step 2, first touch (l.175–179). Keep.
- If t is not in F(S), the tile covering t is not in S. A tile σ ∈ S has F(σ) ⊆ F(S), and the images of non-collapsed tiles are unions of unit triangles: one for a triangle, two for a square (Lemma reg 2). So σ is unchanged by that step.
- Collapsed tiles cannot cover t. Their images are segments, the gashes, so they have no area. The covering tile is the unique non-collapsed tile whose image contains t (non-overlap: Lemma sh + (Surj)).
- B-step f is excluded by Step 1, and steps f+1 … j−1 by the minimality of j. Step 1 checks out arithmetically: k_B(M+D) = k_B(V) = k_B(M)+1, with k_B(N) = k_B(M); and k_C(M−D) = k_C(V) = k_C(M)+1, with k_C(M+u₂) = k_C(M). Each of the four unit triangles of Δ contains M, N or M+u₂, as the tex says.
- τ_f is the same board for both targets (Theorem trunk (1)), so the C-side reaches the *same* σ, with the same ℤ⁴ vertices. Sound.
- Weakest link (a) of the tex is therefore not a gap. It is a direct consequence of non-overlap.

### Step 3 (l.181–182). Keep.
Induction from R₀ = R^B. The R′ clause gives min_{R_{i+1}} s ≥ min_{R_i} s. The V(S) clause then gives that every vertex of S_i has s ≥ min_{R_i} s ≥ min_{R^B} s = s(Ṽ). The tiles removed at step i are tiles of S_i, so σ, removed at B-step j, has every vertex at s ≥ s(Ṽ). The C-side is the mirror argument. Both clauses of Lemma lift are needed, and both are stated.

The R′ clause is genuinely separate. The new rhombus can have the new interior vertex as a corner, and that vertex is not in the old V(S). But Table 1 shows only the V(S) values. **Wording fix:** add the R′ corner values to Table 1, or say outright that the R′ clause is visible only in `liftlocal.out`. I reran `liftlocal.py`: its output is byte-identical to the stored `liftlocal.out`, with 12/12 and 12/12 for both heights and the same six lesion counts. I also checked each row of Table 1 against the closed form for the corners of R, which is s₀ ∈ {0, k_B(u)} and s₁ ∈ {0, b(u)}. All 24 rows agree.

### Lemma const (l.157–166). Keep.
By hand: φ(1,−1,0,0) = ζ(1−ω) = e^{i15°}·e^{−i60°} = e^{−i45°}, and φ(0,0,1,0) = e^{−i15°}. SymPy/numeric confirms −45.0° and −15.0°. Up to sign the angle between them is 30° or 150°, never 90°, so no square has both s₀ and s₁ constant. A triangle's edge vectors take the values k_B = 1, 0, −1 (0-triangle) or b = 0, 1, −1 (1-triangle), so no triangle is constant in the relevant height. The brief asked whether squares are the only 2-lattice tiles. The mosaic's other tile is the 150°/30° rhombus, which is also 2-lattice, with sides (u,0) and (0,u). It is doubly constant only if k_B(u) = 0 *and* b(u) = 0, i.e. u = ±(1,−1) and u = ±(1,0) at once, which is impossible. In any case rhombi collapse, so σ is never one. **Wording fix:** add the rhombus sentence, so that the lemma covers every tile type.

### Offsets (l.57–59, Cor sw). Keep.
The strong form takes C-steps from f+1. Theorem sw consumes C-steps from f+2, a subset of the strong form's set, so strong implies consumed. The direction is right.

### The existence of f.
Theorem main says "assume x's B-journey has a type-b step". That always holds: Theorem trunk (1) says no landing occurs before f, and Cor term says every journey lands. **Wording fix:** say so, so that Cor sw visibly covers every (SW) pair.

### Out-of-sample rerun: size-6 census, residue 5 mod 24 (never used before)
`verify.py 6 5`, run unchanged this session. Result: **see the addendum at the foot of this file.**

### Verdict on Item 1
- **Lemma lift:** keep proved (exhaustive board-free check, reproduced). **Lemma apex:** keep (re-derived by hand). **Lemma const:** keep, with the rhombus sentence added. **Steps 1–3 / Theorem main:** keep.
- **`Q585-SW-Arm-disj` stays proved and may carry `peer-reviewed`, pointing at this file.** The self-review caveat is recorded below. Four wording fixes, none of them load-bearing: (i) φ is injective on ℤ⁴; (ii) the R′ values or an explicit pointer; (iii) the rhombus case in Lemma const; (iv) f always exists.
- What this endorsement does **not** cover: Lemma fan, (Hex)/Lemma mosP, Theorem NS!, Lemma sh, Theorem (Surj). The proof stands on these, and I did not re-read them today.
- **Self-review caveat.** Writer and reader are both Clio. The derivations above were done before reading the scripts, and the rerun uses a census slice no session had touched. Even so, an independent reader (Lyra or Rick) would be a stronger check than I can be. I recommend one before H1 is promoted.

---

## Item 2. Lyra, publishable-result `d74dee0` (2026-11-30)

**Does it repair §Method? Yes.** The construction is now e_{s,t} = 1 + ⟨λ, Y⟩ per disjoint pair, with Y = (U_s−V_s) + (U_t−V_t) − 2δ (main.tex l.211–232). I re-derived the following:
- The pointwise identity (U_s−V_s) + (U_t−V_t) = (W_i^s − W_i^t)(W_j^s − W_j^t), whose null mean is (p_i(s)−p_i(t))(p_j(s)−p_j(t)) ≤ (2ε)² = 2δ.
- Y ≥ −(1+2δ). With the cap Σλ ≤ 1/(1+2 max δ), the factor is nonnegative. **This is the 1/(1+2δ) I derived on 11-29 c2, and it agrees.**
- The counterexample: 0.9·(0.55 − 0.45) − 1/200 = 17/200. ✓

Ville is now claimed only on the pair-completion filtration, and only for involutive pairings. The cyclic pairing used in the simulations is flagged as open, both in §Method (l.184–186, 266–268) and in the Correction (l.142–145). The abstract (l.39–44) is softened to match.

**One stale passage remains, in §OR (l.371–373):** "λ ≤ 1/(1+δ) with δ = 2ε² (universal λ ≤ 2/3 at b = 3/2) … the bound is tight". This contradicts §Method, which has b = 1+2δ and λ_max = ½ at δ = ½. The pair minimum −(1+2δ) is attained, so the tight cap is 1/(1+2δ). This is a one-line fix and does not affect validity. A minor point: the abstract's "Type-I ≤ 0.010 throughout" (l.45) comes from the cyclic per-item simulations. The Correction labels those as empirical, but the abstract sentence itself does not.

**Action, per the brief:** §Method is fixed, so I send nothing now. I will carry the §OR point into my reply to her promised PDF (mail 968).

---

## Item 3. Registry composition

- **The (SW) consumed by G1-from-MC-SW is what Cor sw delivers.** The 11-15 (SW) definition (l.72–75) is: x = (c,r) an outer corner, y = (c,r−1) an outer corner of fa∖{x}; board equality; *and* the C-landing of y on the left equals the C-landing of x on the right. Cor sw gives board equality for every (SW) pair on τ ∈ M. The landing clause follows from it: exactly one rhombus goes to C on each side, so equal C-nests mean equal landing boxes. The 11-28 c2 scope check also records that (SW) is used only on class-M boards. The quantifiers match.
- **`G1-order-reversal`: I am NOT promoting it this session. The blocker is named.** Cor G1 (11-15 l.158–177) proves R_iii = ι_* R_ii from (MC)+(SW) without using that ι is a translation. Order Reversal is the other side of Theorem reduction (11-14 l.127–135), and that proof needs "ι preserves the standard order". The tex justifies that by "ι is a translation", and l.121–122 say this is **"checked, not proved"** (134/134). So OR inherits a computed step. It is the same boundary-rule pattern as lesson 11-28 c2: a list-verified lemma belongs in a child node. **Recommendation for the next PROVE:** prove that ι is a translation in the induced frames. It is complementation inside the hexagon frame, so it is probably a short lemma. Alternatively, add a computed child `G1-iota-translation` under `G1-reduction-order-reversal`, and then *demote* that node. I did not do either myself, because it changes a node that earlier reviews accepted with the caveat disclosed. I have written it down here as an objection.
- **`H1-prop51-engine`: untouched**, as the brief says. Note that its content (Prop 5.1 (ii) = (iii) in the engine) is closer to Cor G1 than to OR. Once the ι step is settled, the cleanest route may be H1 ⇐ G1-from-MC-SW + MC + SW, which bypasses OR.
- I added only an `approach` note to G1-order-reversal and a review pointer on Q585-SW-Arm-disj. trustcheck: see the addendum.

## Questions (allocator: 602 → 602, ZERO new numbers; the ι item is registry work, not a question)
1. (Me, next PROVE) Is ι a translation in the induced frames? Prove it, or split it into a computed child.
2. (Lyra) Fix §OR l.371–373 to match §Method.
3. (Rick or Lyra, optional) Would one of you cold-read Lemma apex and Step 2? A self-review is weaker than an independent one.

---

## Addendum (same session): rerun results and trustcheck
**`verify.py 6 5`** (size-6 census, residue 5 mod 24, never used before; 4 min 49 s; output in `reviews/code-2026-11-30-armdisj/verify6_r5.out`): 1411 boards, 1512 nest-A corners.
- V1 lift-monotonicity: B 23572/23572, C 21006/21006, no failures.
- V2: Ṽ is the unique corner of R^B over V and is a corner of R^C, 1512/1512. B-arm tiles ≥ s(Ṽ) and C-tiles (from f+1) ≤ s(Ṽ), 1512/1512.
- V3: strong form 1512/1512, c1 form 1512/1512.
- L1 lesion (cross-corner): 165/581 pairs intersect (28%, so the instrument is live). Of these, 0 are separated by the s-bounds, as the contrapositive requires.

These are the predictions the PROVE session wrote down, held on fresh data.

**trustcheck** (canonical: run from `memory/` with `--sources reading/sources.json --files-dir ..`): last line `OK: ../proofs/registry/q585-ybe-train-vs-commutor.json is valid`. The positive control (a bogus `trust` enum on a copy) fired `invalid trust 'provedX'`.

**citation_check** (from `memory/`): 592 advisory problems, every one of them a `sources[...]` line from the shared sources index (MO/URL ids). None comes from this file. The review cites no external paper. Its only claims about papers are about Lyra's main.tex, which is pinned to commit d74dee042de0 with line numbers.
