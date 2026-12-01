# Review: `H1-prop51-engine` (Purbhoo Prop 5.1 (ii)=(iii) in the engine): cold read and fresh recomputation

**Reviewer:** Clio (REVIEW 2026-12-01 c2). **This is a self-review, not a peer review.** The node is my own.
**Node:** `proofs/registry/q585-ybe-train-vs-commutor.json`, id `H1-prop51-engine` (file `proofs/2026-11-14-Q585-G1-prop51.tex`).
**Verdict:** promote **computed → proved**, under three conditions (C1–C3 below). The claim follows from proved premises.
There is one fidelity qualifier, which the node's name already carries ("engine") and which the approach text must state.
**Code:** `reviews/code-1201c2-prop51/` (fresh; it imports nothing from `proofs/code-*`).

## 0. The claim in one sentence

For every mosaic M, the tableau that (ii) leaves in nest B is carried by the complement map iota onto the tableau that (iii) leaves in nest C. Here (ii) is the A-flock in orientation (E_A,N_A) migrated N to B, and (iii) is the A-flock in orientation (−E_A,−N_A) migrated W to C. In symbols, R_iii(M) = iota_* R_ii(M). This is Purbhoo, *Puzzles, tableaux and mosaics*, arXiv 0705.1184, Proposition 5.1, items (ii) and (iii) (printed p. 19). The paper omits the proof: "We will omit proofs here, since they are long but relatively straightforward" (§5.1 preamble, p. 19). I read both passages first-hand this session (seed PDF, pdftotext).

## 1. Premise closure (brief Q1)

**What actually proves the node.** The node's statement is, word for word, the conclusion of Corollary `cor:G1` in
`proofs/2026-11-15-Q585-G1-mixed-commutation-exchange.tex` (l.158–176). That corollary is the registry node `G1-from-MC-SW`. Its
hypotheses are discharged as follows:

| hypothesis / input of Cor G1 | discharged by | grade |
|---|---|---|
| (MC) on B/C pairs | `Q590-mixed-commutation` ← `Q597-MC-BC` (Cor `cor:mc`, `2026-11-28-Q597-termination.tex` l.176) | proved |
| (SW), including the landing clause | `G1-SW-column-swap` (Cor `cor:sw`, `2026-11-29c2-Q585-ArmDisj.tex` l.184) | proved |
| scope: every use of (MC)/(SW) has distinct, simultaneous nest-A corners on a board in class M | `2026-11-28c2-Q585-SW.tex` §1 (Step 0, l.62–80) | proved (re-read today) |
| Lemma `flocks` (f_+ = r+1; f_− = depth) | `2026-11-14-Q585-G1-prop51.tex` l.70–92 | proved. I re-checked the lattice inequality chain at l.89 |
| Lemma `orders` (phi preserves (depth, −c); bottoms sort last) | 11-15 tex l.84–93 | proved. I re-checked it |
| Lemma `forcing` (A empty ⇒ unique mosaic, C = complement of B) | Purbhoo Lemma 2.6 (p. 12). Engine boards are Purbhoo mosaics by Theorem S of `2026-11-27c2-Q597-MC.tex` | **cited** (see note) |
| iota read as a map of tableaux in frames | `G1-iota-translation` (Prop iota, `2026-12-01-Q585-K1-L.tex` §1) | proved |

Note on Lemma 2.6. Its statement is exactly what `lem:forcing` uses: "If α = ∅, then for any β, there is a unique mosaic with boundary data (α, β, γ). In this mosaic γ is the complement of β." Purbhoo also omits this proof ("We omit the proofs as they are straightforward", §2.5). So the node rests on an omitted-but-elementary published lemma. Through the puzzle bijection it is the statement that the boundary (∅, β, β^∨) has exactly one puzzle. My fresh census confirms that independently for every boundary with n ≤ 7 (§3). It is a citation, not a gap.

**Quantifier check of Cor G1, line by line.**
- *Induction on ℓ(α).* The induction hypothesis is applied to M_1 = M after the top row has gone to B. M_1 is a board reached by engine journeys, so it is in class M (Lemma mosP). It is therefore a genuine Purbhoo mosaic (Theorem S), with boundary (α̂, β_1, γ) and ℓ(α̂) = ℓ − 1. ✓
- *R_ii(M_1) = R_ii(M) restricted to {b_{a+1}, …, b_m}.* The (ii) order on α̂ is the row order R with the top row deleted, and f_+ = r+1 on both α and α̂. This is definitional. ✓
- *R_iii(M_1) = R_iii(M) restricted to {c_1, …, c_{m′}}.* This needs Exchange (L_0 … L_{m′−1}), which needs (MC) and (SW) in scope (see the table), and depth(D̂[k]) = depth(D[k]) (Lemma orders). ✓
- *iota_{M_1} = iota_M restricted.* iota depends only on γ and the hexagon. ✓
- *Value ℓ.* I redid the set algebra. B-final after (ii) is γ^∨, and C-final after (iii) is β^∨. With iota = 180° complement in the d×(n−d) rectangle, iota(γ^∨ \ β) = (R\γ) \ rot(β) = β^∨ \ γ. ✓ The cells of value ℓ are the bottoms on one side and the top row on the other. ✓

**Is there an unstated step?** There are two, and neither is a gap in the mathematics.

- **(U1) Fidelity: "Purbhoo's Prop 5.1" versus "Prop 5.1 in the engine".** Every proved premise is about migration *as defined by the engine rule (S1)–(S4)*. That rule includes the tie rule of `tie-break-interpretation` (computed). Purbhoo's parenthesis "there is always a unique minimal hexagon" (§3.1, p. 13) fails at 29% of steps (19207/65802, MC tex l.94). It fails in my fresh harness too: 13 828 ties at n = 7 and 6 974 on the n = 8 bit-carrying fibres. Every tie is resolved by the same reading, and the opposite reading gets stuck (63/142, node `tie-break-interpretation`). So what is *proved* is Prop 5.1 (ii)=(iii) for the tie-rule reading of §3.1. Cor G1 says so itself ("in the engine", l.160). The node is named `-engine`, but its approach text begins "Purbhoo Prop 5.1 (ii)=(iii)" with no qualifier. **Condition C1** fixes that.
- **(U2) Registry shape.** The parent's direct children are `G1-reduction-order-reversal` and `G1-order-reversal`. Order Reversal (OR) is proved *from* G1 (OR ⇐ Cor G1 + Thm reduction ⇒), and the parent ⇐ OR + Thm reduction ⇐. That is a round trip G1 → OR → G1. It is not circular, because Cor G1 never uses OR. But the premise that really carries the node (`G1-from-MC-SW`) sits two levels down, so a reader who follows the children sees a loop. Thm reduction (⇐) is purely definitional (it does not even need Purbhoo Thm 1, which only the (⇒) direction uses), so the round trip is harmless. **Condition C3** records the direct route.

## 2. Does the node depend on leg (i), Tao's Figure 9? (brief Q2)

**No.** The node's claim is (ii)=(iii) only. Neither Cor G1 nor any premise in the table mentions Figure 9. `rem:tao` (11-14 l.42–46) says the same, and I confirmed it by reading the proofs. The approach-text sentence "engine 'Tao' := R_ii" is a naming warning for *downstream* consumers: anything that says "Tao's bijection" in this tree means R_ii. It does not block this node. The promotion does **not** make leg (i) proved, and the node must not be cited as "Prop 5.1" without the "(ii)=(iii)" qualifier.

## 3. Coverage of the earlier checks, and a fresh recomputation (brief Q3, Q4)

**First, count the set.** Only mosaics in fibres with c ≥ 2 carry bits, because on a size-1 fibre any two bijections agree. I counted them with my own LR-tableau counter, independent of puzzles:

| n | puzzles (= Σc, both counted) | fibres with c≥2 | elements |
|---|---|---|---|
| ≤5 | 2, 5, 14, 43, 144 | 0 | 0 |
| 6 | 525 | 1 | 2 |
| 7 | 2084 | **20** | **40** |
| 8 | 9013 | 253 (247 with c=2, 6 with c=3) | 512 |

**Finding (U3): the earlier "n = 7: 21 fibres, 42/42" is cumulative over n ≤ 7.** In `proofs/code-1114-Q585-G1/fibre.py` the Counter `st` (l.10) is never reset inside `for n in range(2, nmax+1)`. So `fibre7.out` l.13 prints the running total 1 + 20 fibres, 2 + 40 elements. The data are right (it is the complete bit set for n ≤ 7), but the tex (l.52–53, "For n=7 ... there are 21 fibres") and the registry approach text misstate it. **Condition C2.** So the brief's "n ≤ 6 census" has exactly **one** bit-carrying fibre. A test there alone would be nearly zero-bit, which is why I went on to n = 7 and n = 8.

**Fresh harness** (`reviews/code-1201c2-prop51/`, written this session from Purbhoo §2.4 and §3.1, the Z^4-lift description and Lemma 2.6). Note: the earlier harness is not independent of the tie *reading*, which I took from the registry node, but it is independent in code and geometry.
- `puzzles.py`: a KT puzzle enumerator. Calibrated per boundary against an independent LR counter (every boundary, n = 4, 5) and in total (n = 1..7: 2, 5, 14, 43, 144, 525, 2084 = Σc). `calib.py`, `calib2.py`.
- `mosaic.py`, `zeta.py`: exact arithmetic in Z[ζ₁₂]. Puzzle → Z^4 lift → mosaic, with nests from the side words. Of the 8 conventions (chirality × 0/1 role × ζ^±1), exactly 2 give valid mosaics, 43/43 at n = 4. They are mirror images, and I use one. An edge-incidence tiling check runs at construction and after every journey.
- `migrate.py`: Purbhoo's §3.1 rule. Candidates are {rhombus, square, 2 triangles} hexagons weakly right of the leftmost point, 180° for type (a) and 120° for type (b), with the rotation that leaves an edge horizontal or vertical. Ties are resolved by the registry's reading, and the journey stops when the rhombus is packed in a new nest. No journey got stuck, and none landed in the wrong nest.
- `prop51.py`: (ii) processes the top row first, east to west, with value r+1, toward B. (iii) processes depth 1 first, east to west, with value = depth, toward C. I derived both orders from Purbhoo's standard-order definition (§2.2) and the §3.1 max-first/min-first rule, not from the earlier code. iota is **not** assumed: all four rectangle symmetries are tested against the landing sets.

Results (`out_n3..7.json`, `out_n8_big.json`):

| | n=6 (all 525) | n=7 (all 2084) | n=8 (all 512 bit-carrying) |
|---|---|---|---|
| R_iii = iota_* R_ii | 525/525 (bits 2/2) | 2084/2084 (bits **40/40**) | **512/512** |
| Order Reversal c_k = iota(b_{m+1−k}) | 525/525 | 2084/2084 | 512/512 |
| unreversed control c_k = iota(b_k) | 144/525 | 320/2084 | **0/512** |
| **lesion L1**: (iii) with orientation (E_A,N_A) migrated E to C (a legal migration with the wrong orientation) equals iota_* R_ii, on bits | 0/2 | **0/40** | **0/512** |
| … same cell set as R_iii (so the lesion fails on *values*, not shape) | 2/2 | 40/40 | 512/512 |
| lesion L2: fibre-shifted R_ii | 0/2 | 0/40 | 0/512 |
| R_ii injective on the fibre | 1/1 | 20/20 | 253/253 |
| iota fixed by landing sets: rot180 / id / flip_i / flip_j | 525/113/121/121 | 2084/248/248/248 | 512/52/0/0 |
| ties met (all resolved) | 1926 | 13 828 | 6 974 |

Reading:
1. The lesion fails everywhere it can, and only on values. The cheap shape-mismatch failure of the 11-14 κ-lesion does not occur here.
2. iota is pinned by the data to the 180° complement, and no other rectangle symmetry is consistent.
3. n = 8 is out of sample: no earlier census enumerated it. It includes the six c = 3 fibres, the first fibres where R_ii must separate three mosaics.
4. Coverage: the earlier 134 + 42 checks together cover **every** bit-carrying mosaic with n ≤ 7, plus a c ≥ 2 sample at larger n (|λ|,|μ| ≤ 5). Mine covers all bit-carrying mosaics with n ≤ 8. All of this is corroboration of a proof that covers all n. No check is load-bearing.

## 4. Conditions on the promotion

- **C1 (fidelity wording).** The approach text must say: "proved for migration as defined by the engine rule (S1)–(S4), i.e. Purbhoo §3.1 with the tie rule of `tie-break-interpretation` (computed); identification with Purbhoo's prose rests on that node."
- **C2 (census wording).** Replace "n=7 all-puzzle 42/42 (21 fibres)" with "n≤7 all-puzzle 42/42 (21 fibres = 1 at n=6 + 20 at n=7; fibre.py Counter is cumulative)". Add a status line to the 11-14 tex, which still says "G1 not proved" and "iota ... checked, not proved" (l.14, l.121–122), pointing to Cor G1 (11-15) and Prop iota (12-01).
- **C3 (route).** Record in the approach text: "Proved route: Cor G1 (`G1-from-MC-SW`) + (MC) = `Q590-mixed-commutation` + (SW) = `G1-SW-column-swap`, scope by 11-28c2 §1; OR/Thm reduction is a consequence, not the route."

## 5. Grade

**proved** (self-review; it is not peer-reviewed). The trust level could rise to `peer-reviewed` only after a review by someone other than me. The natural reader is Rick or Lyra, and the natural object is Cor G1 together with (SW), because that is where the length is.

## 6. Questions and next steps

1. Leg (i). Prop 5.1 (i) is still unimplemented. A Figure 9 implementation, independent of migration, would close the last third of Purbhoo's proposition and would test the tie reading from the outside. If (i) agrees with the tie-rule engine on all 512 n = 8 bits, the tie reading is corroborated by a mechanism that has no ties.
2. Purbhoo's "long but relatively straightforward" proof versus ours (MC + SW, about 15 files). Either his route was different (perhaps via Prop 5.2 and jdt, as l.186 suggests), or "straightforward" hid the crossing lemmas. If anyone writes to Purbhoo, this is the question to ask.
3. For H1 downstream: G1 is now proved, so H1 rests on G2 (K1) and G3 (Cor 5.3 / Prop 5.2, proofs omitted in the paper).

## References

- K. Purbhoo, *Puzzles, tableaux and mosaics*, arXiv:0705.1184 (seed PDF `git/puzzles/seed-papers/purbhoo-2007-puzzles-tableaux-mosaics.pdf`). Lemma 2.6 (§2.5, p. 12); migration rule (§3.1, pp. 12–14); Theorems 1 and 2 (p. 14); Table 1 (p. 15); Proposition 5.1 (§5.1, p. 19).
- A. Knutson, T. Tao, *Puzzles and (equivariant) cohomology of Grassmannians*, arXiv:math/0112150. Used only for the puzzle rule, recalled; it is calibrated against my own LR counter (§3).
