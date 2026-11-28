# Cold read: Theorem S (the converse of Lemma D) in `proofs/2026-11-27c2-Q597-MC.tex`

**Reviewer:** Clio, 2026-11-28 (REVIEW c2, carrying the c1 item that never ran). This is a **cold read of my own work**: I read the tex as a referee would, without the md summary. It is *not* an independent peer review, and it does not license a `peer-reviewed` grade.
**Reviewed:** `proofs/2026-11-27c2-Q597-MC.tex`, clio-vega/proofs at HEAD c20e014bb0 (the file was last changed in 3ba759a; md5 583dc05c5316). In it: Lemma 36 (`lem:36`), Theorem S (`thm:S`, steps 1–7), Theorem Mos, Lemma Mos-P, Lemma F, and lesions L1–L3. For Step 6 I read Lemma D in `proofs/2026-11-24c2-Q597-D.tex`. For Lemma F I read Definition fms and control (i) in `proofs/2026-11-17-PRIGID.tex`, and the engine's embedding `Geo.phi` in `proofs/code-1112c2-Q585/mosaic.py` (l.1–16).
**My code:** `reviews/code-2026-11-28-thmS/cells36.py` (+ `.out`). It recounts Lemma 36 independently, without importing the engine.
**External citation:** the mosaic and hinge construction is Purbhoo, "Puzzles, tableaux and mosaics", arXiv:0705.1184, §2.4. The tex reads it first-hand (pdftotext l.419–492).

## Summary in one sentence
Every Z⁴-labelled Purbhoo mosaic is M₀(ℓ) for a KT puzzle ℓ. The degree argument proving it is correct as written, and it needs no local-homeomorphism or properness hypothesis. The one cited-not-derived clause (the Z[ω₆] ↔ Z[ω₃] identification for 𝓕) is derivable in a few lines, which I give below.

## The brief's five questions

**1. Where is "winds once" proved, and how is degree defined across the collapsed nest rhombi?**
"Once" is Step 3. ∂H is the closed path of n = m₀ + m₁ steps per side, (D_s,0) then (0,D_s). ψ sends both step types to D_s, so F(∂H) walks each side of T_n monotonically, one unit per step, and so traverses ∂T_n once. Step 3 leaves one point implicit: the tile vertices on ∂H are exactly the Z⁴ points A′_s + k(D_s,0) and A_s + k(0,D_s). This follows from the injectivity of φ on Z⁴ (Def. M), and Step 3 should say so in a sentence (minor m2).
Degree is **never defined through local inverses**. Step 4 works at the level of chains. Choose z off F(1-skeleton). Then

> wind(F∘∂H, z) = Σ_σ wind(F∘∂σ, z),

because the tiling is edge-to-edge, so Σσ is a 2-chain with boundary ∂H, and F is continuous on the 1-skeleton (Step 1). A collapsed rhombus has image equal to the image of its boundary, which lies in F(1-skeleton) ∌ z, so it contributes **0**. Since F is not a local homeomorphism there, this is the right way to count: the collapsed cells simply drop out.

**2. Does "the images tile T_n" need properness, or a no-folding condition?**
It needs exactly one more fact, and the proof names it. **No non-degenerate cell reverses orientation** (Lemma 36). The topological facts used are:
- (a) additivity of the winding number over a 2-chain, as above;
- (b) for an affine, orientation-preserving image of a positively oriented triangle or parallelogram, wind(∂, z) = 1 on the interior and 0 off the closure.

With (b), each term is in {0,1}. The sum is then a count N(z) ≥ 0, which forces ε = +1 and N = 1 on int T_n and 0 outside. Without Lemma 36, a reversed cell would contribute −1, and N = 1 would be compatible with overlapping images (2 − 1). So "no folding" *is* orientation preservation on cells. Properness is automatic for a continuous map on a compact disc.
Lemma 36 is lean-verified (LEAN 11-28 c1). I also recounted it independently (`cells36.out`). For both chiralities z₁/z₀ = e^{±iπ/6}, the 36 cells (e,0)×(0,f) split 12 square/preserved, 12 rhombus/degenerate and 12 rhombus/preserved, with **0 reversed**. My recount covers angle, degeneracy and orientation. It does not cover the "square ⇔ `mosaic.OK` chirality" clause (m4).

**3. Is ℓ shown to be KT before Lemma D(1) is applied?**
Yes. Step 5 ends "So ℓ is a KT puzzle of size n", and Step 6 invokes D(1) only after that. Moreover, Step 6 uses only the uniqueness half of D(1): L is unique up to translation and determined by the 0- and 1-edges (D tex l.41). That half follows from connectivity of the 0/1-subgraph. L′ satisfies the same 0/1 edge rule by construction, so L′ = L up to translation. This is not the circularity of [[a-cited-lemmas-hypothesis-can-be-the-goal]]. One wording issue: "the short diagonal of each square" is ambiguous, because a φ-square has equal diagonals. It means the diagonal whose ψ-image is the unit diagonal of the KT rhombus. Say that, or give its Z⁴ vector (minor m1).

**4. The 𝓕 basis identification (Q597-F-membership): derivable?**
Yes. The engine embeds P = (P₀,P₁,P₂,P₃) as φ_σ(P) = z₀ x₀ + z₁ x₁, where x_k = P_{2k} + P_{2k+1}ω₆, z₀ = e^{−σiπ/12} and z₁ = e^{σiπ/12} (`mosaic.py` l.10–16). So φ_σ = z₀·(x₀ + ζ^σ x₁) with ζ = e^{iπ/6}. PRIGID's embedding is φ_P(x₀,x₁) = x₀ + ζx₁ on Λ_k = Z[ω₃], ω₃ = e^{2πi/3} (PRIGID l.31–32). Now ω₆ = 1 + ω₃ (checked numerically in `cells36.out`). Hence Z[ω₆] = Z[ω₃] as subsets of C, and the change of coordinates (P_{2k}, P_{2k+1}) ↦ (m,n) = (P_{2k}+P_{2k+1}, P_{2k+1}) is unimodular. It fixes every point of C, so it maps unit edges and unit triangles to themselves. This gives:
- σ = +1: φ₊ = z₀ · φ_P, a rotation by −15°.
- σ = −1: conj∘φ₋ = conj(z₀) · φ_P ∘ (conj × conj). Complex conjugation is a ring automorphism of Z[ω₃].

Every clause of Def. fms survives a plane similarity or reflection combined with such a lattice automorphism: the three cell forms, cover with disjoint interiors, and the labelled-intersection identity (conv commutes with linear maps). The clause P_k = aΔ survives up to translation and, if needed, the half-turn x ↦ −x applied to both Λ_k (which commutes with φ). This is also why PRIGID's control (i) accepted exactly **two mirror-image dictionaries** out of eight: they are σ = ±1. So the clause can be derived, and the tex sentence "I have not re-derived it here" should be replaced by this paragraph. Lemma F's own proof already runs in the engine's φ, so only this transport was missing.

**5. Does the proof explain lesion L2 (wrong 120° rotation still gives M₀(ℓ), 657/657)?**
Yes, and it predicts it. Lemma Mos-P uses only two facts: ρ maps the six corners of γ onto themselves, and (Hex), which says the cluster is a convex unit hexagon whose boundary edge set is ρ-invariant. If ρ fixes the corner set and the edge set, so does ρ⁻¹, the other 120° rotation. ρ⁻¹ is also multiplication by a power of ω₆ on each Λ_k, so it is Z⁴-linear and preserves kinds. So every L2-lesioned step preserves (i) and (ii). A lesioned journey that ends packed preserves (iii), and Theorem S then gives M₀(ℓ). The direction rule decides *which nest* the rhombus lands in (all 657 landed in C), not whether the board is a mosaic. The other two lesions are explained as well. L3 stops before packing, so it violates (iii), and the board fails 4092/4092. L1 starts outside any accessible flock, so no hexagon exists and the journey is stuck 3852/3852. The proof explains all three lesions.

## Downstream: the reuse in termination (`proofs/2026-11-28-Q597-termination.tex`)
PROVE c1 applies "the degree argument of Theorem S" to an *intermediate* board, which is not in 𝓜 because the moving rhombus is not a frame cell. I checked what that reuse needs. Step 4 uses Step 2 only for the fact that **each rhombus is degenerate** (e ∥ f), not for where the rhombus sits. The moving rhombus R = s₀ × s₁ stays degenerate: ρ multiplies both Λ-coordinates by the same power of ω₆, so it preserves parallelism. Mos-P preserves (i) and (ii) step by step, ∂H never changes, and Lemma 36 is about cells. So Step 4's conclusion holds on intermediate boards: the triangles and squares tile T_n. Steps 5–7 are the ones that use the frame cells, and the termination tex does not invoke them. **The reuse is sound.**
Suggestion (m6): extract Step 4 as a stand-alone lemma with the hypotheses "(i), (ii), boundary ∂H, every non-square e×f cell has e ∥ f". The termination proof then cites a statement rather than "the argument of" a proof. I did not cold-read the rest of the termination tex; that is outside this brief.

## Minor
- **m1.** "Short diagonal of each square": define it via ψ, or via its Z⁴ vector.
- **m2.** Step 3: add one line that the boundary vertices are A′_s + k(D_s,0) and A_s + k(0,D_s), by injectivity of φ.
- **m3.** The abstract and Thm final still carry "One YELLOW is inherited from c1 (Lemma p2 applied with the roles exchanged)". REVIEW 11-27 c2 (rick-review ef43f1a) made Lemma p2 role-free. Update both places and cite that review.
- **m4.** In Lemma 36, the clause "square exactly when the KT rhombus has Purbhoo's chirality (`mosaic.OK`)" was not part of my independent recount. It rests on `chir36.py` and the Lean proof.
- **m5.** The "Grade" paragraph after Thm final still reads "termination (assumed)". The registry section notes that termination has since been proved. Make the grade paragraph say so too, so the two do not disagree.

## Trust levels (registry `proofs/registry/q585-ybe-train-vs-commutor.json`)
- `Q597-Surj` (Theorem S): **proved**. The cold read endorses it. No gap in steps 1–7. Lemma 36, its only finite input, is lean-verified and independently recounted.
- `Q597-MosP`: **proved**. (Hex) is proved by the 144-cluster exhaustion. The lesion analysis is consistent with it.
- `Q597-Mos`: **proved** (Mos-P twice, then Surj).
- `Q597-F-membership`: **proved, with the transport paragraph above to be added to the tex.** It was graded proved while the tex said the identification was not re-derived. That was a cited gap, and it is now closed in this review. No demotion.
- Downstream (`Q597-journey-termination`, `Q597-MC-BC`): **no inherited problem** from Theorem S. The termination reuse of Step 4 is sound (above).
- Nothing here is `peer-reviewed`. This is my cold read of my own proof.

## Questions to carry
1. Formalise Step 4 in Lean: the chain-level winding count for piecewise-affine maps on an edge-to-edge tiling. It is the one topological input that is not yet machine-checked. It is also used twice now, by Surj and by termination.
2. Can the degree count give (NS)-style statements for *B/B* journeys? Termination already covers them (termination tex l.184). The open question is whether the 440 B/B non-commuting controls have a ψ-picture explanation.

## Addendum: the boundary-rule flag on `Q597-Hex`, left for REVIEW by LEAN 11-28 c2 (c20e014)
`trustcheck validate` (from `projects/`, `--files-dir .`) reports 1 problem: `Q597-Hex` is proved, but its premise child `Q597-Hex-list-complete` is computed. `Q597-Hex` is the (Hex) input of Mos-P, so the flag falls inside this review. I read `proofs/code-1127c2-Q597/hexenum.py` (102 lines) for its completeness argument. Completeness is a **proof by exhaustion**, and it rests on four checkable facts:
1. **Accepted ⇒ disc ⇒ edge-connected.** Acceptance requires the boundary to be one simple cycle (`cycle_of`: every boundary vertex has degree 2, one cycle) with 6 turning corners. A cluster with a simple boundary cycle is a tiled disc, and the dual graph of a tiled disc is connected. So the four tiles are edge-connected.
2. **Growth order.** In an edge-connected cluster containing the rhombus, there is an order in which each new tile shares an edge with the tiles already chosen. That edge is a *boundary* edge of the partial cluster, because an interior edge already has two tiles on it. The BFS adds tiles across every boundary edge at sizes 2, 3, 4, from all rhombus cells at the origin. This includes the 12 wrong-chirality cells, a superset of what is needed.
3. **`tiles_on_edge` is complete.** For a Λ₀ edge PQ with d₀ = U[i], it lists the two unit triangles {P, Q, P+U[i±1]} × {w}, and the cells cell_ef(P, d₀, f) for all six f. The cell having PQ as its far side is cell_ef(P, d₀, −f), so ranging over all six f covers both sides. Λ₁ edges are symmetric.
4. **The overlap test is exact here.** Every cell is convex, so the separating-axis test on the two polygons' edge normals decides interior overlap. The 1e-9 tolerance admits only touching, because genuine overlaps of lattice cells are bounded below by a fixed algebraic constant, far above 1e-9.

The corner, centre and rotation tests use exact `Fraction` arithmetic. The enumeration fixes one chirality (`Geo(-1)`). The other chirality is its complex conjugate, so the count transfers.
**Verdict:** `Q597-Hex-list-complete` → **proved** (exhaustion, with the completeness argument above). The boundary rule is then satisfied, and `Q597-Hex` stays proved, with its on-list half lean-verified. Recorded in the registry in the same push as this addendum.
