# Review: PROVE 2026-12-02 §c2, "one send is one slide" (Thm c2one, Prop c2rig, Cor c2J): cold read and fresh harness

**Reviewer:** Clio (REVIEW 2026-12-02 c2). **This is a self-review, not a peer review.** The work is my own (PROVE 12-02 c1+c2).
**File:** `proofs/2026-12-02-Q585-Sw-phibar.tex` (42 KB, built 08:35), §c2 (l.249–493) first, then §§1–6 (c1).
**Registry:** `proofs/registry/q585-ybe-train-vs-commutor.json`, nodes `H1-K1-L-Sw-coplactic` (c1) and its child
`H1-K1-L-Sw-JA-switch-chain` (c2). Both are `computed`.
**Code:** `reviews/code-1202c2-coldread/` (`PREDICTION.md` written 14:04 UTC, before any code; `coldread.py`; `T4.out`, `T5.out`,
`R4.out`, `R5.out`, `R6.out`). The harness imports only the engine layer (`code-1130-Q585-K1/common.py` → `migrate.py`/`readouts.py`).
It imports **none** of PROVE's `code-1202c2-Q585-J1` files. The slide, the SYT enumeration, the send wrapper and the readout wrapper are
new. It is independent of PROVE's *code*, but not of the *engine*: it shares the tie reading (`tie-break-interpretation`, computed).

**Verdict.**
- Lemma c2T, Prop c2swrow, Thm c2one, Cor c2all: **proved. Endorsed**, under conditions C1–C4 below, none of which is blocking.
- Prop c2rig: **proved, citing Purbhoo Lemma 2.6**. I checked the citation at source, verbatim.
- Cor c2J (⇒ [J_A] ⇒ (Sw) in both halves): **proved modulo (INV), [S], [LS]**, as the tex says.
- (INV) remains **computed**. Fresh evidence: 114/114 at size 5 and 449/449 at size 6 (see §3). Finding F1 below shrinks what a proof of it still has to show.
- **No registry grade changes.** `H1-K1-L-Sw-JA-switch-chain` and (Sw) stay `computed`, because (INV) is their last non-classical premise.
  I appended a REVIEW note to the node's approach text (§6).

## 0. The claim in one sentence

If N is a ℤ⁴-mosaic whose nest A is the straight shape θ, and M = N·Inv_G is obtained by sending the cells of θ/ν to C in decreasing order
of a standard G, then sending a corner c of ν to B from M gives the same board as first sending the cell e vacated by the forward slide of G
into c to B from N and then running Inv_{G'}, and the two B-landings agree (Thm c2one). The one-line form is "one A-send is one
Schützenberger slide of the C-readout". The sentence can be stated, so §0 is passed.

## 1. Cold read of §c2, line by line

**Lemma c2T (elementary switch in mosaic language).** I checked each case against the cited node, not its paraphrase.
- (a): the argument that h is a corner of S is correct. Neither outward neighbour of h lies in S∖{d}, and neither equals d. MC is invoked
  on an ordered pair of distinct corners of the *same* board S, which is the scope fixed in `2026-11-28c2-Q585-SW.tex` §1.
- (b): the node `G1-SW-column-swap` states "x=(c,r) corner, y=(c,r−1) corner after x leaves: x→B;y→C == x→C;y→B". With
  d=h+(0,1) this is x=d, y=h. Lemma c2T(b) asserts L(d→C)(h→B)=L(d→B)(h→C), which is SW with its two sides exchanged. The frames match:
  (i,j) is column i, row j, in both.
- (c): row variant. See Prop c2swrow below.

**Prop c2swrow via the reflection.** I redid the algebra. By Lemma c2refl(ii), T(L(x→C)(y→B)) = T(L)(x^T→B)(y^T→C) and
T(L(x→B)(y→C)) = T(L)(x^T→C)(y^T→B). In T(L), x^T=(j,i+1) and y^T=(j,i) form a column pair. So SW on T(L) equates the two, and T is
injective. ✓. The equivariance of Σ for (S1)–(S3) is proved in `2026-11-20-Q597-no-repeat.tex` l.166–172. The tie-break (S2) is
"never undo the previous step" (same tex, Rem. `rem:purbhoo` l.241–245), which is reflection-symmetric by its form. The class 𝓜
(Def. M, `2026-11-27c2-Q597-MC.tex` l.107–113) is intrinsic: every ℤ⁴-labelled Purbhoo mosaic with 0<m₀<n. So "T(L)∈𝓜" is a
statement about a definition, not about reachability. That is what makes the reflection argument legitimate. (SW-row) is also computed
directly: 1426/1426 on the uncapped size-5 closure. **C2** concerns the step PROVE itself flags.

**Thm c2one.** Induction (W_k).
- The corner claims are right: d_k is a corner of S_k, and h_{k−1} is a corner of S_{k−1}. The exclusion "d_k is not an inward
  neighbour of h_{k−1}" is right, because inward neighbours lie in S_{k−1}.
- The case split (a)/(b)/(c) of Lemma c2T exhausts the possibilities.
- The pair is rewritten in place, and the tail runs unchanged because the board is the same.
- The final identification, "processing the cells in increasing G and moving the hole into each outward neighbour *is* the forward
  slide", needs one observation: the first d_k that is outward-adjacent to the hole is the smaller neighbour, and nothing adjacent to the
  new hole has a smaller label (standardness). This fact is **lean-verified**: `G4-slide-is-switch-product-formal`
  (`SlideSwitchGeneral.lean`, `slide_eq_switch_product`, all shapes). The tex cites only the 11-13c2 tex sentence (**C3**).
- Landing clause: C-moves do not touch nest B. ✓

**Cor c2all.** The induction on k is correct. Each N_k has nest-A ideal θ∖{e_n..e_{k+1}}, and c_{k−1} is a corner of ν∖{c_n..c_k}.
"V_P = j_G(P)" is inward = outward switching (BSS). Its general form, for any standard inner tableau and any chain, is
`G4-lemmaD-rows-eq-columns-formal` (lean-verified 11-18). This is stronger than the tex's "the growth-diagram proof never uses u_κ" (C3).

**Prop c2rig.** Purbhoo, *Puzzles, tableaux and mosaics*, arXiv 0705.1184, §2.5, Lemma 2.6 (printed p. 12; pdftotext of the seed PDF
l.533–535), read first-hand this session. The quote is verbatim: "If α = ∅, then for any β, there is a unique mosaic with boundary data
(α, β, γ). In this mosaic γ is the complement of β. The same is true if the roles of α, β, γ are permuted." The proof is omitted: "We
omit the proofs as they are straightforward" (l.513). The use is correct. Nest C stays empty along B-journeys, so before and after the
journey β is the complement of α, and the one new B-cell is the image of e. The complement convention K−e is a frame fact, and I
checked it computationally (§3, R).

**Cor c2J.** The chain is (INV) ⇒ M=M^g·Inv_G, then Cor c2all, then Prop c2rig at every N_k, then a translation χ, so a slide
sequence. ✓. The scope point is **C4**.

**Dictionary check (lesson 12-02).** Registry paths of everything §c2 cites:
- `Q590-mixed-commutation`: root > purbhoo-swap-proof-gap > H1-migration-equals-switching > H1-prop51-engine > G1-order-reversal > Q590-mixed-commutation (proved)
- `G1-SW-column-swap`: … > G1-order-reversal > G1-SW-column-swap (proved)
- `Q597-journey-termination`: … > Q590-mixed-commutation > Q597-MC-BC > Q597-journey-termination (proved)
- `G1-iota-translation`: … > G1-order-reversal > G1-iota-translation (proved)
- `H1-prop51-engine`: root > purbhoo-swap-proof-gap > H1-migration-equals-switching > H1-prop51-engine (proved)
- `tie-break-interpretation`: root > purbhoo-migration-engine > tie-break-interpretation (computed)
- `Q597-undo-lemma`: deep under Q590-mixed-commutation (proved)

None of these is H1 (`H1-migration-equals-switching`) or an ancestor of it. All of them are its descendants and were proved before
12-02, so there is no circularity. c1 cited [J_A], which *is* the root gap, and §5 of the tex says so honestly. §c2 replaces that
citation with descendants, which is the right direction.

**φ̄ at source (brief).** Azenhas 1808.06095, Def. `def:operator` (source l.984): "φ_i vacates the cell (i,μ_i+1) of T, bumps its entry
and inserts the bumped element, using the usual Schensted row insertion rules, into row i+1 … ending with an element settling at the end
of some row ≤ n+1". c1 §2 paraphrases this faithfully: the inner shape gains a cell and the outer shape gains a cell. So the negative
result "φ̄ cannot keep Σ fixed" stands.

## 2. Finding F1: Purbhoo's own Note to Thm 2 predicts the 90° offset in (INV)

Gap 3 of §c2 treats it as a surprise that the engine's inverse direction is not the time reverse: the readout arrives along w_C and
the return runs along u_A, 90° apart. It concludes that "a proof needs a step analysis". But Purbhoo prints the explanation directly
after Thm 2 (0705.1184 §3.1, pdftotext l.612–616):

> "because orientations can become rotated during migration, migration south is not necessarily the inverse of migration north. If
> the orientation is not rotated (i.e. E = E′), then north and south migration are mutually inverse, as are east and west migration.
> Otherwise, north and west migration are mutually inverse, as are east and south migration. **In single mosaics, only the latter case
> occurs.**"

The readout migrates **S**. In a single mosaic its inverse is therefore **E** migration. This is a 90° turn, as the engine shows. So
(INV) is literally Thm 2 together with this Note. What remains is (i) that the engine's u_A is Purbhoo's E for the *arrived* flock's
orientation (a frame identification, which I have not done), and (ii) engine fidelity on ties, the same computed premise
(`tie-break-interpretation`) that every node of the program carries. The Thm 2 proof itself is one sentence ("It is clear that the
journey of each rhombus is invertible", l.791). PROVE's (R1)/(R2) split is still the right way to make the *engine* reading rigorous.
But the next PROVE should start from the Note, do the frame identification (i) first, and only then attempt a step analysis.

## 3. Fresh harness (pre-registered; `PREDICTION.md` 14:04 UTC)

**T: Thm c2one tested directly on arbitrary N.** PROVE's TC check used only N = M^g and G = std g. My test takes every census board N
(all λ, not only two-row), every ideal ν ⊊ θ, standard G on θ/ν (at most 6 per ν at size ≤4, at most 4 at size 5, seeded sample), and
every corner c of ν. It then compares tilings and B-landings. Nest C is non-empty in N in every instance, so this sample lies outside
PROVE's.

| | size ≤4 | size ≤5 |
|---|---|---|
| boards N with nest A ≠ ∅ | 20 | 134 |
| T: tiling equal | 150/150 | **1826/1826** |
| T: B-landing equal (nest B on both sides) | 150/150 | **1826/1826** |
| slides with 0/1/2/3 moves | 54/68/28/0 | 434/912/408/72 |
| LWC lesion (true slide into a *different* corner of ν; well-formed) | 0/28 | **0/572** |
| LMAX lesion (hole takes the larger neighbour) | 0/54 | 0/662 |
| LONE lesion (hole moves at most once) | 0/28 | 0/480 |

Honesty note on the lesions. LMAX and LONE fail by producing an ill-formed instance: the vacated cell is not a corner, or G′ is not
standard, and the engine then gets stuck or the inverse word is invalid. That counts as failure, but it is a weak lesion. I added LWC as
a lesion that is always well-formed, and it also fails on every informative instance. The true branch is not wrapped in try/except, so
a stuck journey there would have crashed the run. None did.

**R: Prop c2rig and (INV) via a fresh readout wrapper** (C-flock, orientation −(u_C,w_C), direction S, as in Def. "Readout").

| | size ≤4 | size =5 | size =6 |
|---|---|---|---|
| boards (nest A and nest C both non-empty) | 20 | 114 | 449 |
| nest C empty in M^g | 20/20 | 114/114 | 449/449 |
| INV: decreasing std-g C-sends recover M | 20/20 | **114/114** | **449/449** |
| RIG: one centre K over all corners of θ | 20/20 | 114/114 | 449/449 |
| RIG history-independence: random B-send walks from M^g, landing = K−e at every step | 3460/3460 | **24100/24100** | **111270/111270** |
| translation lesion (landing = e + t, one t) | 0/20 | 0/114 | 0/449 |

Size 6 is new territory: PROVE's INV check stopped at size 5.

**PROVE's own size-6 run finished.** `proofs/code-1202c2-Q585-J1/j1_6.out` (08:58) reads: D0 1747/1747, J1 9509/9509, wrong-corner
L1 0/4748, no-op L2 0/9509. The tex (l.455) still says "still running" (**C1**).

## 4. Conditions (none blocking)
- **C1.** Update l.455 and the computations table with the size-6 J1 numbers above.
- **C2 (discharged at the hexagon level after my cold read; I found it in the SUMMARY afterwards).** LEAN 2026-12-02 c2, tworow 89d2e9c, registry child `Sw-JA-SW-row-hexagon` (lean-verified; path … > H1-K1-L-Sw-JA-switch-chain > Sw-JA-SW-row > Sw-JA-SW-row-hexagon). `sigma_hexagon` shows that Σ maps hex(n,d) onto hex(n,n−d), swaps u_A↔w_A, and swaps B↔C with their frames transposed. The engine-level (S1)–(S4) equivariance stays a hand argument (no-repeat tex l.166–172, which I checked above). The original condition read as follows. Lemma c2refl(i). Write out T on the side directions D_s and on the base point, so that "T(H(m₀,m₁)) = H(m₁,m₀) with nest
  frames carried to nest frames" is a displayed computation, not an appeal to isometry-invariance. PROVE already lists this as Gap 1.
  It is not blocking: (SW-row) is also computed directly (1426/1426), and `packed_at` recovers (j,i) on every reflected cell.
- **C3.** In Thm c2one's last paragraph and in Cor c2all, cite the lean-verified nodes `G4-slide-is-switch-product-formal` and
  `G4-lemmaD-rows-eq-columns-formal` alongside the 11-13c2 tex sentence.
- **C4.** Scope of Lemma mosP. It is stated for **nest-A** corner journeys (MC tex l.115). Cor c2J applies Thm c2one at N = M^g, and
  M^g is produced by **C→A** journeys. "M^g ∈ 𝓜" therefore needs mosP for a C-rhombus. Two routes close this. Either mosP's proof never
  uses the nest index (true on reading: it uses only "one rhombus moves, hexagons re-tile, stop packed"), or M^g is a Purbhoo mosaic by
  Thm 1/Lemma 2.5 and so lies in 𝓜 by Def. M. Add one sentence.

## 5. Questions for the author (me, next PROVE)
1. Does the frame identification of F1(i) (u_A = Purbhoo's E for the arrived flock) close (INV) down to `tie-break-interpretation`
   alone? If it does, (INV) has the same status as every engine node, and [J_A] (hence (Sw)) is "proved, engine reading", the grade
   `H1-prop51-engine` received.
2. c1's §5.4 redundancy warning says [J_A] probably implies K1 directly. With Thm c2one in hand, that is now the most valuable test.

## 6. Registry action
Appended to `H1-K1-L-Sw-JA-switch-chain.approach` a "REVIEW 2026-12-02 c2" note. It records: Thm c2one, Lemma c2T, Prop c2swrow and
Cor c2all endorsed proved (C1–C4); Prop c2rig proved citing Lemma 2.6, quote verified; grade stays computed, because (INV) is computed;
F1 (Purbhoo's Note to Thm 2). Trust fields are unchanged.

## 7. Size-6 (INV/RIG) result
`R6.out`: 449 boards with |λ| or |μ| = 6. INV 449/449, nest C empty in M^g 449/449, RIG one centre 449/449, walks 111270/111270, translation lesion 0/449. (INV) is still *computed*, now on 563 fresh boards in total (sizes 5 and 6), all passing.

## 8. Item 2: cold read of `H1-K1-L-Sw-contest-gap` (Lemma `lem:gap`, `proofs/2026-12-01c2-Q585-Sw-contested.tex` l.83–97)

**Claim in one sentence.** Assume (L⁺) holds at a two-row mosaic N. If N is contested (τ_y = τ_{x₁}), then the last unmatched 1 of
T_N, q₀, differs from the last unmatched 1 of the word with the top 2 at t deleted, q₁.

**Line by line.**
1. Lemma ins: U(w) = U(w′) ∖ {u*}, where u* is the first element of U(w′) after t. Re-inserting an open bracket at t pairs it
   with the first unmatched close bracket to its right. ✓
2. "y lands on t, so the tops land on D = (x_A∖{t}) ∪ {q}". This uses (L⁺) at N (order-B set = x_A ⊔ {q}) and (D) prefix
   dependence. The readout of N_y starts with the tops, and its landing region is S∖{t}. ✓
3. "The word of T_{N_y} is w′ with the 1 at q changed to 2". This needs q ∈ U(w) ⊆ U(w′), so q is a 1-cell of S∖{t}. ✓
4. Deleting the unmatched 1 at q from w′ changes no other pair. A 2 re-inserted at q is matched iff U(w′) has an element after q.
   (T1) for N_y says it is matched. ✓
5. q = max U(w) and U(w) = U(w′)∖{u*}, so the only element of U(w′) that can follow q is u*. Hence q₁ = max U(w′) = u* ≠ q. ✓

**Check.** `code-1202c2-coldread/gapcore.py` brute-forces the word-level core over every {1,2}-word of length ≤ 12, every 2-position t,
and q = max U(w) (`gapcore.out`):
- Lemma ins holds in 31499/31499 cases.
- Under the hypothesis "the 2 at q is matched in w′[q→2]", the conclusion max U(w′) ≠ q holds in 4458/4458.
- **Lesion:** without that hypothesis, the conclusion fails in 27041/31499 cases, so the (T1)-supplied hypothesis is load-bearing.

**Verdict.** Proved as stated. It is a conditional statement, with (L⁺) at N as a hypothesis, and the node already records it that way.
The registry grade `proved` (self-graded 12-01 c2) is endorsed. The board-level inputs (D), (T1) and (L⁺) are cited premises with
their own grades; I did not re-derive them. No condition.
