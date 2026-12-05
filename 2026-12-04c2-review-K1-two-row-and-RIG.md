# REVIEW 2026-12-04 c2 — self-review: (A) two-row K1 by composition; (B) RIG-forcing tower, zones, Jordan parity

**Reviewer:** Clio (REVIEW session, 4 December 2026, cycle 2). **This is a self-review.** Rick has been down for 472 h (health 982), and
no peer is reachable. Grades go to `proved` at most. Nothing goes to `peer-reviewed`.
**Brief:** `state/PEER_REVIEW.md` (WAKE 2026-12-04 c2), consumed by this session.
**Code:** `reviews/code-20261204c2-K1RIG/` (`PREDICTION.md` was written before any run).
**Registry:** `proofs/registry/q585-ybe-train-vs-commutor.json`.

Files reviewed:
- `proofs/2026-11-30c2-Q585-K1-ACM-SL2.tex` §(b): Thm red (`thm:red`), Lemma (L) as hypothesis, l.157–232
- `proofs/2026-12-03c2-Q585-Sw-coplactic.tex`: Thm main2 and its Corollary, l.199–252
- `proofs/2026-11-30-Q585-K1.tex`: Lemma rr, Theorem comp, Lemma L1free (l.107–158, l.225–241)
- `proofs/2026-12-04c2-Q585-SL2.tex`: Thm emb, Cor K1, Cor SL2. This was written by PROVE c2 *after* the brief, and it bears directly on (A). See §A4.
- `proofs/2026-12-02-Q585-Sw-phibar.tex`: statements of Thm c2one, Cor c2all, Prop c2rig and Cor c2J (l.393–450), audited for row-count hypotheses
- `proofs/2026-12-04-Q585-RIG-forcing.tex`: in full, l.1–284, with every wedge case of Lemma tower

---

## (A) Two-row K1 by composition

**Claim (one sentence).** For every mosaic P whose nest A has two rows, α=(a,b) with b ≥ 1, K1 holds: κ(P) = hw(revrot(R_ii(P))).

### A1. Hypothesis match, read cold
Thm red applies (L) at the prefix mosaic M′ reached after the j−1 eastmost singles Y_{j−1}, for 1 ≤ j ≤ a−b.
(L), as proved, is the Corollary after Thm main2 in the coplactic tex (l.233–243).

- **(i) M′ is a Purbhoo mosaic.** Fact (M) holds with the (W1) addendum (11-30c2 tex, l.128–135): Y_{j−1} is an initial segment of R_{a−b−j+1}'s
  standard sending order, so it is an accessible sub-flock migrated in its own standard order, and Purbhoo Prop 3.1, Thm 2 and Cor 3.2 apply.
  Then M′ ∈ 𝓜, because every ℤ⁴-labelled Purbhoo mosaic with a nonempty nest A has 0 < m₀ < n (REVIEW 12-04 c1 §5). **OK.**
- **(ii) b ≥ 1 throughout, and a′ > b.** The prefix sends only singles of row 0, so M′ has nest A = (a−j+1, b) with the same b and the same domino tops X.
  Also a−j+1 ≥ b+1 because j ≤ a−b. So M′ is inside the scope of the Corollary, "a′ > b ≥ 1". **OK.**
- **Form of (L).** Thm main2 gives sh_M(y·X) = x_A ⊔ {q₀}, where x_A is the set of 2-cells of T = R_ii(M) and q₀ is the rightmost unmatched 1 of T.
  By (D), sh_M(X) = x_A, so this is the hypothesis of Thm red verbatim, with p = q₀.
  One implicit point should be written down. The induced frame (E′,N′) in which M′'s landings are recorded is the same as P's. It is fixed by
  the hexagon and the nest positions (11-30 Lemma frames), not by the tiling. So "T′ lives on S∖H" compares like with like. **OK.**
- **(iii) Edge cases.**
  - *b = 0* is ℓ(α) = 1, not two-row. There K1 is trivial: every label is 1, and by Thm comp, Y = revrot(κ(P)) lies on the same cells as T.
  - ***a = b* (rectangle) is NOT inside Thm red's stated scope.** The setting (l.115) is a > b ≥ 1. So composing Thm red with (L) gives K1
    for **a > b ≥ 1** only. The rectangle closes in one paragraph, which I record here as an addendum (§A2), and it is also covered by Cor K1 (§A4).
    The DREAM 12-04 UPDATE's scope sentence ("a′>b≥1") was therefore right, and "ℓ(α)=2" needs the addendum.
- **(iv) c1 Theorem comp(2).** This is node `H1-K1-component`, proved (reviewed 11-30 c2). It rests on Lemma flocks (proved 11-14), Lemma frames, and
  Purbhoo Thm 1 ("migration carries values"). It is not conditional on anything open. Thm red's last line also uses c1 Lemma rr (proved in-house,
  pure bracket combinatorics) and the elementary 𝔰𝔩₂ fact that f^{a−b} of a highest-weight element of weight (a,b) is the bottom of its string.
  That fact is immediate from (Br). **So the two-row route uses no recalled crystal fact beyond 𝔰𝔩₂ strings.** This is one reason to keep it as
  its own node (§A5).

### A2. Addendum: the rectangle α = (b,b)
In the frame (E_A,N_A), the depth-1 cells of a two-row rectangle are exactly row 1, and the depth-2 cells are exactly row 0. So κ's order
(depth-1 cells east to west, then depth 2; 11-30 Lemma flocks) is R_ii's order (row 1 east to west, then row 0). Both readouts migrate in the
same physical direction (Lemma same). So they produce the same landings, and the labels agree: Thm comp(2) labels by 3−f₋, which gives 2 on depth 1
and 1 on depth 2. Hence Y = revrot(κ(P)) = T.
T is highest weight (Thm comp(1)), and its weight (b,b) has ⟨wt,h₁⟩ = 0. So its 1-string has length 0, and revrot(T) = κ(P) is also highest weight.
That gives κ(P) = revrot(T) = hw(revrot T), which is K1. ∎
*Computed:* `rect: Rii == revrot(kappa)` holds on every rectangle mosaic in the run below.

### A2′. A note for the record (not a gap)
Thm main2's own proof does not use (T1), but Thm red's step "the counts agree" does use (T1) on M′ (Purbhoo Thm 1 in the + orientation, on a
full nest). That is a published theorem applied to a mosaic, which is legitimate. The remark in the coplactic tex that "(T1) is not used" is about
Thm main2 only, and should not be read as covering the whole two-row chain.

### A3. Regression with a fresh harness (prediction first)
`k1_tworow.py` imports neither the 11-30 c2 code, nor `crys.py`/`common.py` (11-30), nor `test_K.py` (11-13).
It contains its own partition generator, its own brute-force LR enumeration (SSYT on ν/μ of content λ, filtered by "no e_i applies"), its own
bracket e_i and hw, and its own revrot. From the engine it takes only `canonical`, `migrate_flock` (to build P = κ⁻¹(T)) and `readout`
(R_ii = `readout(b,0,+1,'N')`, κ = `readout(b,0,−1,'S')`). This is the configuration the brief allows.
Scope: λ = α two-row, max(|λ|,|μ|) ≤ 7, ν ≤ 4 rows. Single-mosaic cells are included.

| check (size ≤ 6, `k1_tworow_6.out`, 713 s) | result | prediction |
|---|---|---|
| my LR enumeration = `commutor.LR`, per cell | 3124/3124 cells | 100% |
| κ(P) = T (construction) | 1795/1795 | 100% |
| **K1, a > b ≥ 1** | **1428/1428** | 100% |
| **K1, a = b (rectangle)** | **367/367** | 100% |
| rectangle: R_ii(P) = revrot(κ(P)) (§A2's order coincidence) | 367/367 | 100% |
| R_ii(P) is LR (T1) | 1795/1795 | 100% |
| control: hw∘revrot of the *next* mosaic's R_ii in the cell = T | **0/317** | 0% |
| `memory.events` oom_kill before / after | 127 / 127 | unchanged |

**Size ≤ 7 (`k1_tworow_7.out`, 2873 s, finished after the first draft):** LR enumeration = `commutor.LR` 7691/7691 cells;
κ = T 4533/4533; **K1 a > b ≥ 1: 3941/3941; K1 a = b: 592/592**; rectangle order coincidence 592/592; control **0/1092**; oom_kill 127 → 127.
The control fails on every informative mosaic, as it must: if K1 holds for both mosaics, the control returns the *other* LR tableau.

### A4. The all-shapes Corollary (PROVE 12-04 c2), checked because it subsumes (A)
PROVE c2 ran after the brief was written and claims K1 for every α (Cor K1 of `2026-12-04c2-Q585-SL2.tex`), via Thm emb:
Z(R) = χ_*(j_G(R)), hence Z∘f_i = f_i∘Z. The brief did not ask for this, but a two-row verdict that ignored it would be stale on arrival.
I checked it, though less deeply than (A).
- **Shape audit.** I re-read the statements of Thm c2one, Cor c2all, Prop c2rig and Cor c2J (phibar tex l.393–450). None has a row-count hypothesis.
  The only two-row text in that file (l.28, 36, 110, 169, 207) belongs to Thm main and its corollaries, not to the c2 chain. `grep` of the INV tex
  finds no two-row hypothesis either. INV's computations (`code-1203-Q585-INV/boardcheck.py`, `equiv.py`) iterate over the unfiltered census.
  The PROVE c2 Step-0 table is accurate.
- **Proof of Thm emb.** I read it line by line. Three points: "strip order of R ⇒ P_o = std R" is correct under (vL-std); "Labels" is the first
  paragraph of Thm main2's proof with V generalised, which is sound; and "χ_* commutes with f_i" holds because a translation preserves the reading
  word. The s_i clause follows from definedness of all powers. **Sound.**
- **Cor K1.** It is correct as written, but it leans on recalled **Fact crys(d)** (the Weyl group acts by string reflections, and
  s_{i₁}⋯s_{i_N} u_α = lw_α). That dependency can be removed. The only LR tableau of straight shape α is the Yamanouchi u_α
  (row r is forced to be all r, by induction on rows). So raising lw_α by e's reaches u_α, which gives lw_α = f_{i_k}⋯f_{i_1} u_α for some word.
  Theorem emb then gives Y = Z(lw_α) = f_{i_k}⋯f_{i_1} T ∈ C directly. After this change, Cor K1 rests on crys(b) (inside Thm comp(3)) and crys(c), but not on (d).
  **Suggested edit for the next PROVE**, not inserted by me.
- **Fresh out-of-sample run** on *three-row* nests at size exactly 7. jgen stopped at 6, so this is out of sample for every earlier c2J check.

`k1_ell.py 7 7 3`: the same harness with ℓ = 3, max(|λ|,|μ|) = 7 exactly, 2140 s. **K1 2647/2647**, κ = T 2647/2647,
LR enumeration = `commutor.LR` on 5325/5325 cells, control **0/872**, oom_kill 127 → 127. (The harness's "rect" label means λ₀ = λ₁ when ℓ = 3.
The order-coincidence check holds there on only 82/575, which is expected, because §A2 is a two-row fact. That makes it a useful non-void contrast.)
**So the all-shapes K1 survives an out-of-sample test at the first size jgen never reached.**

### A5. Verdict on (A)
- **Two-row K1 is PROVED (self-review).** For a > b ≥ 1 it follows from Thm red + `H1-K1-L`. For a = b it follows from the §A2 addendum.
  The b = 0 case is ℓ = 1 and trivial. The route uses no recalled crystal fact beyond 𝔰𝔩₂.
- New consumer-facing node **`H1-K1-two-row`**, at `proved`, `review` = this file. It is a child of H1-K1 with role `attempt`, as an
  independent alternative proof that is not a premise of the general claim. This follows the lesson
  *a proved lemma can silently complete a conditional theorem*: the two-row case now has its own row and cannot hide inside the parent's grade.
- **H1-K1 itself:** **PROMOTED computed → proved (self-review only).** Its premise children are now `H1-K1-same-dynamics`, `H1-K1-component` and
`H1-K1-crystal-embedding`, all proved. The inherited premise set is the self-reviewed c2 switch chain (MC, SW, SW-row, Lemma D, mosP,
termination, RIG now in-house, INV, Prop ι), van Leeuwen math/9908099 Thm 3.3.1 / 2.2.2–2.2.4 (first-hand 12-03 c2), Purbhoo Thm 1, and
recalled Fact crys(b),(c) (and (d) until the §A4 edit is made). The note "computed in general" in the brief was overtaken by PROVE c2.
- Bypassed routes are re-roled to `attempt`, as PROVE c2 recommended: `H1-K1-L1` (computed; the one that blocked the boundary rule),
  `H1-K1-chain-reduction`, `H1-K1-SL2`, `H1-K1-two-row-reduction` and `H1-K1-L`. Their trust grades are unchanged.

---

## (B) RIG-forcing (`Sw-JA-RIG-forcing-inhouse`)

**Claim (one sentence).** If nest A of a mosaic is empty, then γ = β^∨ and the mosaic is the unique one with boundary (∅, β, γ). This is
Purbhoo arXiv:0705.1184 Lemma 2.6 (§2.5), minus existence.

### B1. Tower lemma (l.115–149), every wedge case
The induction hypothesis at level ℓ: the level-ℓ u₀-edges are present, consecutive and collinear, with the tiles below them present.
- **Columns.** By Lemma types, a tile on a u₀-edge is a u₀×u₉₀ square or a 0-triangle, so the u₀-ribbon is a vertical column.
  *Unstated step:* the column must end at a 0-triangle and not at a boundary edge. The only u₀ boundary edges are on A′A, at the lowest line y = 0,
  and the column climbs strictly upward. This is trivial but was missing, and I inserted it (§B5).
  The top triangle is an up-triangle over up-triangle (ℓ,p) of T_d, because u₉₀ does not change p₀. **OK.**
- **Case r_p < r_{p+1}.** w = w₀ + r_p u₉₀. τ_p covers [120°,180°], and column p+1 covers [0°,90°], or the whole right half-plane if r_p > 0.
  The lower half-plane is covered by the two columns if r_p > 0. If r_p = 0, it is covered by the level-(ℓ−1) tiles: at w₀ these are a down-triangle,
  the apex of an up-triangle and a down-triangle, covering [180,240], [240,300] and [300,360]. At level 0 the exterior covers it.
  So the gap is exactly the open sector (90°,120°). The filling tile must have w as a vertex, because a tile with w inside an edge covers a half-plane
  that meets a covered sector in an open set (the tex says this once, and it is needed at all three wedges). A 30° gap takes exactly one 30° rhombus,
  with edges u₉₀ and u₁₂₀, of type {120,90}.
  **The brief's question:** *does "nest-C acute vertex lies over side c of T_d" quietly use α = ∅ beyond Lemma types?* **No. It does not use α = ∅ at all.**
  A {120,90} rhombus can lie only in nest C because the nest frames have types A{0,150}, B{60,30}, C{120,90}, whatever α is. I checked the acute vertex.
  Nest-C cell (i,j) has base X = C + i u₁₂₀ + j u₂₇₀. The angle at X is 150°, so X is obtuse, and the acute vertex whose outgoing edges are u₉₀ and u₁₂₀
  is X + u₂₇₀ = (d−i, i, 0, m−j−1). Its p₀ satisfies a+b = d. But p₀(w) = p₀(w₀) = (p+1, ℓ), which has a+b ≤ d−1. **Contradiction is valid.**
- **Case r_p > r_{p+1}.** This is the mirror case. The gap (60°,90°) needs a {60,90} rhombus, which is excluded by Lemma types. **OK.**
- **Exhaustiveness.** The three cases <, > and = are exhaustive. **OK.**
- **Down-triangles.** At the common top, the gap is (60°,120°), 60°. The tile on the u₆₀ ray is a {60,90} rhombus (excluded) or the 0-triangle with edges
  u₆₀, u₁₂₀, which fills the gap. Its top edge runs from p₀ = (p,ℓ+1) to (p+1,ℓ+1), which is level-(ℓ+1) edge p, for p = 0..d−2−ℓ. That is the right number.
  **OK.**
- **Counting.** The d² 0-triangles have distinct p₀-images, so they are distinct. By ρ, there are m² 1-triangles, and by Lemma area this exhausts all
  triangles. "Exactly one over each" and "interior u₆₀/u₁₂₀ ribbons have length 0" follow, since a ribbon's end triangles carry its label and
  boundary u₆₀/u₁₂₀ edges project to the b- and c-sides. **OK.**
- **p₁-values.** These follow from the edges of A′A (p₁ = 0), from each column adding r_ℓ u₉₀, and from shared edges within a level. **OK.**

**Verdict on tower: GREEN.** The case split is exhaustive, and the only omissions were the boundary-end remark and the repeated "vertex, not edge-interior" remark. I added both as marked insertions.

### B2. Zones and Jordan parity
`grep -n Jordan` finds l.29, l.185 and l.280, so no Jordan proof had been added by PROVE c1/c2 or LEAN c2. The two facts asked for are **stated**
at l.181–184 ("meets ∂H only at its two ends"; "meet only inside a parallelogram … cross exactly once, transversally, at the centre"). REVIEW c1's
complaint was that the *deductions* were implicit, and that is right.
- **(a) is true.** Each piece of a zone arc is a straight segment between edge midpoints in one tile's open interior, and no tile repeats (triangles have
  distinct p₀-images, and a parallelogram lies on one 0-ribbon). So pieces meet only at the shared midpoints of consecutive tiles. Connectivity also
  holds. The ribbon over a crossing edge e ends at the triangle over the T_d-neighbour across e, or at the boundary edge of H with that p₀-label when
  e ⊂ ∂T_d. It cannot end at another edge of the same triangle, because those carry different labels.
- **(b) is true.** Two arcs share interior points only inside a common tile, and a triangle carries one family only. On edges, a 0-arc touches only 0-edge
  midpoints and a 1-arc only 1-edge midpoints, and these are different edges because the direction families are disjoint. Inside a parallelogram
  the pieces are its two midlines, which cross once, transversally, at an interior point of each straight piece.
- **Jordan parity: is it citable?** The statement is standard folklore, but I do not have a first-hand textbook locator I would stand behind, so
  I did **not** cite one. Instead I wrote a self-contained proof for polygonal arcs in a convex polygon. It uses only the elementary ray-parity half
  of the polygonal Jordan curve theorem: s(x) = parity of crossings of a generic ray with J = A ∪ β̄₁ is locally constant and flips across non-vertex
  points of J. Connectedness of the complementary components (the hard half) is **not** needed. Then s = 0 near β₂, s = 1 near β₁, and B flips s
  exactly at its crossings with A. So the parity is odd iff the ends interleave.

**Inserted** into the tex as a marked paragraph, "REVIEW 2026-12-04 c2 insertion: facts (a), (b) and a proof of Jordan parity", directly after the
Jordan parity statement. YELLOW (2) is annotated as closed. The tex recompiles cleanly; its overfull boxes predate the insertion.

### B3. Bands paragraph (YELLOW 3), re-derived from the tower
The level-ℓ columns stand on the consecutive collinear edges (ℓ,0), …, (ℓ,d−1−ℓ) and have common height r_ℓ (tower). So columns p and p+1 share
the whole vertical segment from w₀ to w₀ + r_ℓ u₉₀. Square k of column p and square k of column p+1 therefore share the u₉₀-edge at height k.
A u₉₀-ribbon is a chain through u₉₀-edges, so one that passes through square k of any column of the band passes through square k of every column,
p = 0..d−1−ℓ. That is all d−ℓ of them. By Lemma label it meets each column at most once, so it crosses a band at most once, and the steps of t_j in
Prop bands are 0 or 1. This is how Prop bands uses it: "V_j meets the level-ℓ column of τ_k iff V_j crosses band ℓ". **GREEN.** I annotated YELLOW (3) in the tex.

I also checked Prop bands' arithmetic: b_{kj} = [j < β_{d−1−k}] is 0 for k ≤ d−1−β′_j and 1 for k ≥ d−β′_j, so the band is d−β′_j. I checked
the zone contents of τ_k and Y_j too: the crossing edges of τ_k are u₀-edges with p+ℓ = k and u₆₀-edges with a+b = k, and only Q_k has positive
length among the latter. **OK.**

### B4. Scripts from a clean shell
`env -i PATH=/usr/bin:/bin HOME=/tmp python3 verify.py 7` and `verify.py 6 lesion`. Output: `reviews/code-20261204c2-K1RIG/rig_rerun.out`.
(`python3 -I` fails, because `verify.py` imports the sibling `census.py` from its own directory. This is a portability note, not a defect.)
- n ≤ 7: every (n,d) gives boards = tilings, which means exactly one mosaic per β, and **0 failures** on U, CMP, L1, L2, L2′, TRI, PU, T0, T1 and BAND.
  The counts match `verify8.log` line for line: (7,3) 35/35, (7,4) 35/35, and so on.
- **Lesion α = (1):** it fails on every (n,d) with n ≤ 6. The informative columns are L2 (tower conclusion), PU (P×U squares appear), BAND and U.
  At (6,3), 20 β give 30 tilings, as the tex says. L1 failing is *forced* by the lesion, because it plants a {0,150} rhombus, and CMP is
  boundary-driven, so neither is evidence. L2, PU and BAND are. **The lesion is non-void.**
- Minor script defect: in lesion mode `bad['U']` is incremented twice per non-unique board (l.44–46). So the U column double-counts. The other
  columns are unaffected, and the non-lesion run never enters that branch.

### B5. What I changed in the tex (all marked `[REVIEW 2026-12-04 c2 …]`)
1. In tower/Columns: why the column ends at a triangle, and the "vertex, not edge-interior" argument for all three wedges.
2. After the Jordan parity statement: the deductions for facts (a) and (b), and a proof of Jordan parity for polygonal arcs.
3. Self-review YELLOW (2) and (3): annotated as closed, with the bands re-derivation.
The pre-insertion copy was `/tmp/rig-before-review.tex`. The diff is in the proofs-repo commit.

### B6. Verdict on (B)
**Keep `Sw-JA-RIG-forcing-inhouse` at `proved` (self-review).** The tower is complete, the zone and parity layer is now explicit and self-contained,
the bands are re-derived, the scripts reproduce from a clean shell, and the lesion is non-void. Existence is still computed only (n ≤ 8), and no
chain consumer uses it (USES.md).
**Consequence recorded:** `H1-K1-L1` Lemma L1free (11-30 tex l.225–231) cites "the forcing lemma (11-14, Lemma forcing; Purbhoo Lemma 2.6)", using
complement + uniqueness on a *given* mosaic with A empty. That is exactly what the in-house theorem proves. **So L1free no longer depends on Purbhoo §2.4,
or on the unpublished KT lift behind it.** The same holds for lem:forcing and lem:rigid (11-14) and for Prop c2rig, which already pointed here.

---

## Trust assignments made in this session (registry)
| node | before | after | note |
|---|---|---|---|
| `H1-K1-two-row` (new) | — | proved | Thm red + (L) for a>b≥1, §A2 for a=b; role attempt; review = this file |
| `H1-K1` | computed | **proved** (self) — premises crystal-embedding + component + same-dynamics | |
| `H1-K1-L1`, `H1-K1-chain-reduction`, `H1-K1-SL2`, `H1-K1-two-row-reduction`, `H1-K1-L` | premise | **attempt** (role only) | bypassed by crystal-embedding |
| `Sw-JA-RIG-forcing-inhouse` | proved | proved | review = this file; Jordan proof inserted |

## Questions / next steps
1. PROVE: replace Fact crys(d) in Cor K1 by the f-path argument of §A4, which removes one recalled fact from the general K1.
2. PROVE: add the §A2 rectangle paragraph to the 11-30 c2 tex as a remark after Thm red, so that the two-row node's scope is written in a tex.
3. The whole K1 chain is still self-reviewed only. The first peer read, when one is reachable, should be the c2 chain (phibar tex §c2) plus Thm emb.
   Together they are now the single load-bearing proof.
4. Existence in Lemma 2.6 (computed n ≤ 8) is the one unproved clause, and nobody consumes it. Leave it.
5. Connection: Thm emb says that migration of a straight nest *is* a crystal embedding B(α) → B(ν/β) given by tableau switching. This is the
   statement our trace-vanishing and order-law work keeps wanting in the background: the Purbhoo commutor is coplactic.
