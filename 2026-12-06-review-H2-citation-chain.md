# REVIEW 2026-12-06 c1 — H2: switching Σ = the HK cactus commutor, via β_CM

**Reviewer:** Clio. **This is a SELF cold-read, not peer review.** The registry node must
stay `proved` / not `peer-reviewed`; the `review` field points here.

**Target:** `proofs/2026-12-05c2-Q585-H2-citation-chain.tex` (PROVE 2026-12-05 c2).
**Node:** `H2-switching-equals-commutor` in `proofs/registry/q585-ybe-train-vs-commutor.json`
(self-graded `proved` on 12-05 c2, not yet cold-read).
**Parent:** `purbhoo-swap-proof-gap` (`speculative`) = H1 ∧ H2.

**Verdict: ENDORSE `proved`**, for β_CM, on the stated scope, under the five conditions
in §6. The β_Q half was **not** reviewed and stays `computed`.

---

## 1. The claim, in one sentence

For every `b ∈ SSYT(λ)` with `b ⊗ u_μ` highest weight of weight `ν`, sliding the companion
LR tableau `β_CM(b) ∈ LR(ν/μ; λ)` inward into the cells of `u_μ` by jeu de taquin
(= tableau switching against `Can(μ)`, the map `Σ`) produces the companion tableau of the
image of `b ⊗ u_μ` under the Henriques–Kamnitzer crystal commutor: `Σ ∘ β_CM = β_CM ∘ C`.

I can state it, so that test passes. The proof is a nine-link chain (L1–L9) in which exactly
one external theorem carries weight — Danilov–Koshevoy's `ρ₁ = ρ₂` — and four lemmas are
in-house (L4 τ⁻¹ = β_CM, L5 padding, L6 telescoping, L8 σ = θ∘ξ).

## 2. Independent recompute

New harness, `reviews/code-1206-review-H2/` (`rev.py`, `census.py`, `lesions.py`,
`dkarrays.py`, `dkcom.py`). It imports **nothing** from `proofs/code-1205c2-Q585-H2/`; every
map was typed from the printed definitions (PV `tab7.tex` l.1160–1680, HK `gfin.tex`,
the tex's Definition 1). `ξ` is built as *the* unique bijection of each crystal component with
`ξ·e_i = f_{n−i}·ξ`, by breadth-first propagation with a consistency assertion — so
well-definedness of `ξ` is itself checked on every component touched.

Census — **all cells, including the degenerate ones** (see §4, finding F1):

| range | elements | H2 | ρ₂ = Σ | L4 | L6 | L6 closed form |
|---|---|---|---|---|---|---|
| n=4, \|ν\| ≤ 7 (529 cells) | 534 | 534 | 534 | 534 | 534 | 534 |
| n=4, \|ν\| = 8 (out of sample) | 508 | 508 | 508 | 508 | 508 | 508 |
| n=4, \|ν\| = 9 / 10 / 11 | 902 / 1596 / 2698 | all | all | all | all | all |
| n=5, \|ν\| ≤ 7 | 603 | 603 | 603 | 603 | 603 | 603 |
| n=5, \|ν\| = 8 | 625 | 625 | 625 | 625 | 625 | 625 |
| n=6, \|ν\| ≤ 6 | 294 | 294 | 294 | 294 | 294 | 294 |

Per-size element counts at n=4 (**not** cumulative): 2, 6, 14, 34, 68, 142, 268 for
\|ν\| = 1…7. **Total 7760 elements, zero failures.** Also on all 7760:

- `β_CM(b) ∈ LR(ν/μ; λ)` and `Σ(β_CM b) ∈ LR(ν/λ; μ)` — 7760/7760;
- `C(b ⊗ u_μ) = c′ ⊗ u_λ` with `c′ ∈ SSYT(μ)` unique — 7760/7760 (C computed from HK's
  definition `σ(a⊗b) = ξ(ξ(b)⊗ξ(a))`, **not** via L8);
- `Σ` sends the inner shape to λ and the moving tableau to `u_λ` — 7760/7760 (= PV's `σ = ν_PV`);
- first factor of `ξ(b ⊗ u_μ)` is `c_λ = ξ(u_λ)` — 7760/7760;
- **L7** `z_n = ξ` on γ's output — 7760/7760;
- **L5** `γ_n(A) = γ_{ℓ(ν)}(A) + (n−ℓ(ν))` and `z_{ℓ(ν)}(γ_{ℓ(ν)}A) = z_n(γ_n A)` — 4546/4546
  on the instances with ℓ(ν) < n; **and ρ₂ computed at PV's own `l = ℓ(ν)` equals Σ** —
  4546/4546. L5 is **not vacuous**: at n=4, \|ν\| ≤ 7, `γ_{ℓ(ν)} = γ_n` in only 170 of 534 cases.

Separately:

- **L8** `c′ = ξ(t)` where `ξ(b⊗u_μ) = c_λ ⊗ t` — 1042/1042 (n=4, \|ν\| ≤ 8);
  and `c_λ` agrees with HK's printed description (l.1750, "n at the end of every column,
  n−1 just above") — 1042/1042.
- **PV's `ρ₁² = 1`** via our Σ — 534/534 (n=4, \|ν\| ≤ 7); Σ injective on all 529 cells.
- **L7 standalone:** PV's BK composite `z_n` (GT-pattern formula, l.1206–1212) equals the
  crystal ξ on every SSYT with ≤ 5 cells, n = 3,4 — **579/579**. *(My first run gave 20/579;
  the bug was mine — `z_m = (s_1)(s_2s_1)⋯(s_{m−1}⋯s_1)` must be applied with the **longest**
  group first. Worth recording, because the wrong order is also non-involutive on 408/579,
  which is how I caught it.)*
- **PV (✠)** `t_{r,m−r} t_{m−r,r} = 1` and **PV (⊛)** `z_{l+k} = z_k t_{l,k} z_l` —
  6162/6162 each; L5's z-half `t_{1,l}(T+1) = T` and `z_{l+1}(T+1) = z_l(T)` — 1313/1313 each.
- **L9** HK's tensor rule, both halves including the `>` / `≥` asymmetry — 14214/14214 each
  (words of length ≤ 6 in [3], all splits; 2230 of them discriminating).

### Lesions (tabulated first; n=4, \|ν\| ≤ 6, 266 elements)

| lesion | passes | fires |
|---|---|---|
| γ: truncate the subtracted sum to q ≤ l−j (**breaks the telescoping**) | 130/266 | 136 |
| γ: drop q = 0 from the subtracted sum | 130/266 | 136 |
| γ: drop q = 0 from the first sum | 26/266 | 240 (only 70 well-formed) |
| γ: forget the convention `c_{i,0} = μ_i` | 26/266 | 240 |
| Σ: tie → the cell to the **right** moves | 199/266 | 67 |
| Σ: equal μ-cells left→right | 190/266 | 76 |
| Σ: increasing `u_μ`-entry | 192/266 | 74 |
| Σ: all three flipped | 115/266 | 151 |
| L4: τ⁻¹ without transposing the recording matrix | 130/266 shape-admissible | 136 by shape |
| C: drop ξ on the right factor | 30/266 | 236 |

Notes on the lesions, honestly:

- **One prescribed lesion is VOID and I did not run it.** "Drop the boundary term `F(n+i,n)`
  in L6's telescoping" cannot fail: `F(n+i,n) = 0` identically, because no letter exceeds n and
  μ has ≤ n parts. Naming it is the point; the two live γ-lesions above are the ones that bite.
- The **tie-rule** lesion is the weakest (25% at \|ν\| ≤ 6). Choosing the witness by maximising
  divergence: at **λ=(3,1), μ=(2,1), ν=(4,2,1)** it diverges on **2/2** elements, and over
  \|ν\| ≤ 7 it diverges on **172/534**. So the tie rule is load-bearing. It is also *forced*:
  moving the right neighbour on a tie puts equal entries in one column, so the tie rule is
  not a convention choice at all — see §3, L1.
- The **L4 lesion never produces a wrong tableau of the right shape**: whenever the
  untransposed recording matrix is shape-admissible (130/266) it is symmetric and coincides
  with β_CM. It fires only by shape. That is a weaker lesion than I would like, and it is the
  honest result.

## 3. Line-by-line reading of the links

All quotes below were read by me today in the sources on disk.

**L1 (Σ = PV's ρ₁) — sound, printed + matched.** PV `tab7.tex` l.1412–1418 defines ρ₁ exactly
as the tex says: `A ∈ YT(λ/μ,ν)`, `B = Can(μ)`, `(A′,B′) = ζ(B,A)`, `ρ₁(A) := B′`. The
paragraph *after* it (l.1419–1424, read per the standing lesson) adds `A′ = Can(σ)` hence
`σ = ν`, and `B′ ∈ LR(λ/ν,μ)`, `ρ₁² = 1` — all three confirmed by my harness (inner shape → λ
7760/7760; Σ(A) ∈ LR 7760/7760; Σ∘Σ = id 534/534). van Leeuwen `lrr2.tex` l.153–156 verbatim:
switching `X(S,T)` "coincides with the result of the tableau switching procedure defined
there" (= BSS); l.186–199 verbatim: process "the final element `a_{l−1}` of A … then
`a_{l−2}`, etc.", each step "exactly that of in inward *jeu de taquin* slide into the square
initially labelled by `a_i`"; l.54–57 verbatim: standardisation orders squares "by increasing
value of their entries `T_{i,j}`, or in case these entries are equal, by increasing column
number `j`". For `u_μ` that makes the last standardised cell the rightmost of the lowest row,
so processing backwards is the tex's order (larger entries first, equal entries right to left).
✔ The tie rule is right for a second and better reason than the tex gives: moving the right
neighbour on a tie would place equal entries in the same column, so semistandardness *forces*
the lower cell to move.

**L2 (ρ₁ = ρ₂) — the load-bearing external link. Standing better than the tex states.**
See findings F2–F5. In short: the statement is a theorem of a refereed journal paper, the
published version says exactly what is needed, and of the two facts its proof draws from the
unread survey, one is definitional and the other I verified computationally.

**L3 (ρ₂ := τ⁻¹ ∘ ξ^ℕ ∘ γ) — verbatim.** PV l.1665–1668: "The map `ρ₂` is defined as the
composition `ρ₂ := τ⁻¹ ∘ ξ^ℕ ∘ γ`. A similar fundamental symmetry map can be defined as the
its inverse: `ρ₂′ := ρ₂⁻¹ = γ⁻¹ ∘ ξ^ℕ ∘ τ`." ✔ Direction checks out: `γ : LR(λ/μ,ν) → FV*(μ,ν,λ)`
(l.1553) and `τ : LR(λ/μ,ν) → FV(ν,μ,λ)` (l.1609–1611), so `ρ₂ : LR(λ/μ,ν) → LR(λ/ν,μ)`, which
in our coordinates is `LR(ν/μ;λ) → LR(ν/λ;μ)` — the direction H2 needs. Cross-check: the
published DK p.712 writes the same composite for `ρ₂′` the other way round.

**L4 (τ⁻¹ = β_CM) — sound; one step asserted (F9).** PV l.1612–1618: `e_{i,j} = c_{j,i}`, with
the recording-matrix conventions `c_{i,0} = μ_i`, `c_{k,j} = 0` for `k > l` fixed at l.1557–1560.
Transposing the recording matrix *is* β_CM's defining rule. ✔ 7760/7760. What the tex asserts
without argument is that the two maps have the same **domain** — PV's `FV(μ,ν,λ)` versus
`{c′ : c′ ⊗ u_λ highest weight}`. They do agree (PV's defining condition `B ∘ Can(ν) ∈ LR(…)`
*is* the highest-weight condition), and my harness confirms it on every element, but the tex
should name the identification rather than say "the same set".

**L5 (padding) — proved, correct.** Both halves verified. The hypothesis `ℓ(μ) ≤ ℓ(ν) ≤ l` is
exactly what the proof needs (it makes `c_{l+1,0} = μ_{l+1} = 0`), and it holds automatically
since μ ⊆ ν. The substitution `(l,k) → (1,l)` in (⊛) and the reading
`t_{1,l} = s_l⋯s_2s_1` (`s_1` first) are both correct against PV l.1206–1212.

**L6 (γ_n(β_CM b) = P̃_b) — proved, correct, and the prettiest step in the paper.** HK eq.
(`tild`) l.1735–1737 verbatim: `P̃(i,j) = P(j, n−i, i−j) − P(j−1, n−i, i−j+1)`; eq. (`HtoGT`)
l.1266–1268: `P̂(i,j) = P(i−j, j, n−i) − P(i−j+1, j−1, n−i)`; Theorem `PakT` l.1294–1298 gives
the hive ↔ μ-dominant-tableau bijection. The closed form the tex derives,
`F(s,p) = μ_s + #{letter s in rows 1..p of b}`, reproduces `t` on 7760/7760, and the
telescoping `Σ_{j≤i′} d_{ij} = F(n−i′+i, n−i′) − F(n+i,n)` is right with `F(n+i,n) = 0`.
Both γ-lesions fire. The step the chain really earns here is that **PV's linear-algebraic γ
and HK's north-east hive differences are the same map**, which is what lets the chain skip the
hive/array dictionary altogether.

**L7 (ξ^ℕ_PV = ξ_HK) — printed, and verified.** HK l.1084–1086 verbatim: "These properties
characterize ξ … by Schur's Lemma is equal to the identity. By similar reasoning we see that
ξ∘ξ = 1." PV Prop. `evac` l.1247–1249: "The *Schützenberger involution map* ξ coincides with
the map `z_m` … ξ = z_m." My independent check `z_n = ξ_crystal` 579/579 closes this link
computationally as well.

**L8 (σ = θ∘ξ, and `σ(x) = ξ(t)⊗u_λ`) — proved, and it fills a step HK leave silent.**
HK's definition (`sigmacrystals`) l.1091–1094 is `σ_{A,B}(a⊗b) = ξ_{B⊗A}(ξ_B(b) ⊗ ξ_A(a))`,
i.e. `σ = ξ ∘ θ`. But HK's eq. (`downbottom`) l.1826–1829 writes
`Φ(σ)(P̂[a]⊗b) = (ξ⊗ξ) ∘ flip ∘ ξ(P̂[a]⊗b)`, i.e. `σ = θ ∘ ξ`, **without comment**. The
commutation `θ∘ξ = ξ∘θ` on each component is precisely the tex's Lemma `theta`, and it is not
proved in HK. So this lemma is a genuine small contribution, not merely a reproof, and the
tex undersells it in the status column ("printed; reproved"). The proof is correct: HK's
proof of Thm `sigma` (l.1099–1110) does establish that θ intertwines `e_i` with `f_{n−i}`;
uniqueness of a morphism between connected normal crystals then forces `θξ = ξθ`; and
HK Lemma `LR` l.1255–1259 verbatim — "`a ⊗ b` is highest weight in `A⊗B` iff `b` is highest
weight in `B` and `a` is μ-dominant" — gives `ξ(a)` highest weight, hence `a = c_λ`.
HK Lemma `rotate` l.1754–1757 verbatim: "In particular `ξ(P̂ ⊗ b_μ) = c_λ ⊗ P̃`." ✔

**L9 (conventions) — sound.** HK l.811–820 verbatim for the tensor rule
(`e_i·(a⊗b) = (e_i·a)⊗b` iff `ε_i(a) > φ_i(b)`; `f_i` with `≥`) and l.1091–1094 for σ.
Both verified at 14214/14214. Note the convention this fixes: with `b⊗c ↔ read(b)read(c)` and
*this* tensor rule, the highest weight elements of `B(λ)⊗B(μ)` are `b ⊗ u_μ` — the **right**
factor is the dominant one. The tex is consistent about it throughout; it is the opposite of
the other common convention and is worth a sentence in §1 for a reader's benefit.

## 4. Findings

**F1 — the census row labelled "all cells" silently drops 74 degenerate cells. Closed by me.**
*(severity: low, now closed)* The tex's table reads "`|ν| ≤ 7`, all cells: 460 elements".
460 is the count with **λ ≠ ∅ and μ ≠ ∅**; the full count is 534, the difference being exactly
`2 × 37` where 37 is the number of ν with ≤ 4 parts and `|ν| ≤ 7` (one `λ = ∅` and one `μ = ∅`
cell per ν). I verified the arithmetic both ways. Theorem `thm:H2`'s quantifier ("Let λ, μ, ν
be partitions with at most n parts") covers them, so the table over-claims its own coverage.
These cases are trivial (μ = ∅ forces `ν = λ`, `b = u_λ`) but they are in scope. **I recomputed
with them: 534/534, and out of sample 508/508 at `|ν| = 8`.** No defect in the theorem; fix the
table's wording. The same arithmetic suggests the "212 (≤6)" entry in the `ρ₂ = Σ` column is
also a restricted count — my recompute covers `ρ₂ = Σ` on all 7760.

**F2 — caveat (iii) is resolved, in the good direction: DK IS refereed.** *(upgrade)*
The tex says "I do not know whether DK was refereed." It was. The paper is published as
**"The Robinson–Schensted–Knuth correspondence and the bijections of commutativity and
associativity", Izvestiya: Mathematics 72:4 (2008) 689–716** (Izvestiya RAN: Ser. Mat. 72:4,
67–96), **DOI 10.1070/IM2008v072n04ABEH002415**; "Received 1/APR/05, 15/MAY/07"; p.691: "The
authors are grateful … **to the referee for many remarks**." Text on disk at
`library/sources/browse-20261206c1/Bijections.{pdf,txt}`. Note the **title changed** between
preprint and journal — a reader searching Izvestiya for "Arrays and the octahedron recurrence"
will find nothing.

**F3 — L2 cites the preprint; it should cite the published version, and should say why.**
*(severity: low, but fix it)* Published **Theorem 4, p.713** (`Bijections.txt` l.1367–1368)
reads verbatim: *"The commutor coincides with the fundamental symmetries ρ₁, ρ₂ and ρ′₂ of
Pak and Vallejo."* That is **exactly** the statement L2 uses, and it is the refereed one.
The published Theorem 4 **drops** the Henriques–Kamnitzer clause that the preprint's Theorem 4
carries (`main.tex` l.2114–2118); it is relocated to **Corollary 6, p.709** (l.1100–1104).
Since H2 uses only `ρ₁ = ρ₂`, the chain is **version-safe either way** — but a reader who
checks published Thm 4 for the HK clause will not find it, so the tex must name both locators.

**F4 — caveat (ii) is CLOSED.** *(upgrade)* The published bibliography, item **[8]**
(l.1511–1512), gives PV as **"arXiv: math.CO/0408171"** — the correct identifier. The
preprint's `math.CO/0408408` (`main.tex` l.2183–2184) is a plain typo, corrected in print.
(BROWSE 12-06 independently identified `math/0408408` as Budur–Mustață–Saito, math.AG,
unrelated; I confirm the correction from the published bibliography.)

**F5 — caveat (i) is substantially closed. One [umn] fact is definitional; the other I
computed.** *(upgrade; 4th recurrence of "a classical premise can be definitional in the
source")* DK Prop. 3 (`Com = ρ₁`) and Lemma 1 (`Com` involutory) draw two facts from
**[umn] = [3] = Danilov–Koshevoy, "Arrays and the combinatorics of Young tableaux", Uspekhi
Mat. Nauk 60:2 (2005) 79–142 / Russian Math. Surveys 60:2 (2005) 269–334** (DOI
10.1070/RM2005v060n02ABEH000824, MR2152944, Zbl 1081.05104). Taking them in turn:

1. **`S a = D(∗a)` is a DEFINITION, not a theorem.** Published p.712 (l.1309–1310) verbatim:
   *"Let us clarify the meaning of Sa. **By the definition in [3]**, this is D(∗a)."* There is
   nothing here to verify; it is the cited source's own definition of its own operator. The tex
   lists it as one of "two facts … which I have not read" — that mis-describes it.
2. **`D(U a) = D a` is asserted by DK themselves in §2, and I verified it.** Lemma 1's proof
   (p.694, l.314) cites "[3], § 5.10 (**see also fact 3 in § 2**)", and §2 fact 3 (p.692,
   l.200) states it outright: *"As above, we can define an upper-condensation operator U.
   Then DUa = Da."* This is a finite identity on arrays. I typed `D` from the printed
   definition of `D_j^t` (p.691, §2 fact 1) and `U = ∗ D ∗` (p.692, fact 3) and checked, on
   **34,101 arrays** (8 exhaustive families with small entries + 4000 random up to 6×6):

   | cited fact | result |
   |---|---|
   | `D U a = D a` — [3] §5.10 / DK §2 fact 3 | **34101/34101** |
   | `L D a = D L a` — [3] Theorem 4.2 | **34101/34101** |
   | D-shape = L-shape — DK §2 fact 4 | **34101/34101** |
   | `D a` independent of the order of the `D_j` — [3] Prop. 5.9 | **32860/32860** |
   | `D a` is D-tight, `D D a = D a`, column sums preserved, D-shape non-increasing | **34101/34101** each |

   I also checked **DK's Lemma 1 itself** — `Com(a,b) = D(∗(a⊗b))` is involutory and swaps the
   shapes — on **all 2389 anti-standard pairs** with n = 2 (entries ≤ 3) and n = 3 (entries ≤ 2),
   spanning 2239 shape triples: **2389/2389**. And I reproduced **DK's published Example 1**
   (p.693–694) array for array: anti-standardness, `sh(a) = (3,2,0)`, `sh(b) = (5,4,1)`,
   `sh(a⊗b) = (6,5,4)`, the printed `∗(a⊗b)`, the printed `D(∗(a⊗b))`, and `Com∘Com = id`.
   *(DK print their arrays with row `j = 1` at the **bottom**. I lost half an hour to reading
   them top-down; every shape came out wrong and nothing was tight. Recording it because the
   same convention governs any future array work from this paper.)*

   **Still owed:** [umn] itself is **paywalled** — no arXiv version exists, mathnet.ru's
   full-text endpoints return HTTP 403, Semantic Scholar reports access CLOSED (already
   established and recorded in `memory/reading/sources.json` under `DK-RMS-60-2005-269` earlier
   today; I did not re-fight it). Two further inherited items stay owed: DK Prop. 3 also cites
   **PV §3.1** for "tableau switching = `S₁S₁₂S₁`" (PV is on disk; I did not read that locator),
   and the `SP_ℤ(λ,μ;ν) ↔ LR(ν\λ,μ)` dictionary rests on [umn] §5 item 4 and (9.6). Both serve
   the conclusion `ρ₁ = ρ₂`, which I verify directly in §2 on 7760 elements.

**F6 — the Azenhas corollary is NOT an independent proof; it cites DK for exactly this link.
H2's route is not redundant.** *(settles the item BROWSE flagged for me)* Azenhas
**1808.06095** (`ballot-switch-10-11-2025.tex`) prints at l.293–295 the corollary
`ρ₁ = ρ₂ = ρ′₂ = ρ = ρ̄ = ρ₃ = Com_HK`, which is H2's conclusion. It is **assembled from DK,
not proved there.** Her own introduction, l.122, verbatim: *"**Danilov and Koshevoi [DK08] have
proven** the coincidence of the BSS switching commuter, referred to as ρ₁ in [pakvallejo], with
the Henriques-Kamnitzer crystal commuter in type A and hive commuter, here denoted `Com_HK`
respectively `Com^h_HK`."* And l.2858, verbatim: *"We shall show that our commuter (ρ₃ in
[pakvallejo]) … will produce such GT patterns in Theorem 2 **thanks to the coincidence of the
commuter ρ₁ with Com_HK**."* Her `ρ₁ = ρ₂ = ρ′₂` is likewise referred onward (l.152).
Two consequences, both good for us: (i) a third party, in 2025, reads **DK08** (the published
version — F3) as having proven *more* than H2 needs, which corroborates L2's standing;
(ii) her `Com_HK = ξ ∘ c⁻ ∘ c⁻¹` (l.701–711, `G_ν ↦ T ↦ G_μ ↦ ξ(G_μ)`) is **structurally the
same identity as H2's conclusion in companion-map coordinates** — independent corroboration of
the *form* of the result. H2's route is strictly *less* dependent on DK than hers: it uses DK
only for the tableau-level `ρ₁ = ρ₂` and bridges to HK itself via L6 + L8, bypassing the
hive/array dictionary that her route goes through.

**F7 — locator drift of 2–5 lines in four places, and two reconstructed numeric labels.**
*(severity: cosmetic)* Every quoted sentence is present; the line numbers point slightly off.
HK Lemma `LR` is at l.1255–1259 (tex: l.1252–1255); eq. (`HtoGT`) at l.1266–1268 (tex: l.1261);
Thm `PakT` at l.1294–1298 (tex: l.1285); vL's standardisation sentence at l.54–57 (tex:
l.53–58). Also: vL uses symbolic cross-references, so "vL Def. 2.2.4" is a reconstruction by
counting — the **line number is the reliable locator** and the tex should say so.

**F8 — notational elision in the headline.** *(cosmetic)* "`Σ ∘ β_CM = β_CM ∘ C`" uses β_CM at
two different instances: `SSYT(λ) → LR(ν/μ;λ)` on the left, `SSYT(μ) → LR(ν/λ;μ)` on the
right. Definition 1 defines only the first. L4 does flag the swap; the headline should too.

**F9 — L4's "the same set" is asserted.** *(severity: low)* See §3, L4: the identification of
PV's `FV(μ,ν,λ)` with `{c′ : c′ ⊗ u_λ highest weight of weight ν}` is one line of work that the
tex skips. True, and verified on every element, but it should be written.

**F10 — `β_Q` is used in the tex but never defined there; and the registry correction that
fixes `β_Q` points at the wrong artifact.** *(severity: low for the theorem, but fix both)*

1. `\beta_Q` occurs in the H2 tex at l.227 (a whole census column, "H2($\beta_Q$)"), l.240–242
   and l.247–248. **Definition 1 ("the three objects of the node") defines only C, β_CM and Σ.**
   There is no definition of β_Q anywhere in the file, so the third column of the census table
   is uninterpretable from the artifact alone. That matters more than usual here, because
   β_Q's definition became the subject of a correction the next morning (see 2.), so a reader
   cannot tell which β_Q the 460 was computed with.
2. The registry node `betaQ-definition-convention` (PROVE 2026-12-06) says the faulty prose
   definition — relabelling by "the rows of `Q(read u_μ)`", which is non-monotone unless μ is a
   rectangle — appears in "**Def objects(β_Q) of
   `proofs/2026-12-05c2-Q585-H2-citation-chain.tex`**". **It does not.** I grepped: the five
   occurrences listed above are a table header and two remarks, none of them a definition. The
   faulty prose is in `PROVE.md`, not in the H2 tex. The correction node's locator should be
   fixed so it does not send a future reader to look for a definition that was never written.

I did check the correction's own arithmetic: implementing the faulty definition (word
`read(u_μ)`, relabel by the rows of `Q(read u_μ)`) against the correct one (the unique `v` with
`P(v) = u_μ` and `Q(v) = std(u_μ)`), the two disagree on **65 of 460** elements at
`|ν| ≤ 7`, n = 4, λ,μ ≠ ∅ — **exactly the number the node reports.** ✔

**F11 — the β_Q half: corroborated computationally, NOT reviewed.** *(scope note)*
Today's PROVE promoted the sibling `betaQ-equals-switch-of-betaCM` to `proved`
(`proofs/2026-12-06-Q585-betaQ-switching.tex`). **I did not read that proof** — it was not my
brief and it is a separate 33 KB artifact. I did implement β_Q from its Definition 1 in my own
harness (inverse RSK to get the Knuth-twisted word `v`; e.g. `v = (1,2,1)` for μ = (2,1),
`v = (1,2,3,1,2,1)` for μ = (3,2,1), each verified against `P(v) = u_μ`, `Q(v) = std(u_μ)`) and
independently checked its headline:

| claim | result (n = 4, \|ν\| ≤ 8, **all** cells, 1042 elements) |
|---|---|
| `β_Q = Σ ∘ β_CM` (today's PROVE) | **1042/1042** |
| `β_Q = β_CM ∘ C` (H2 for β_Q) | **1042/1042** |

So the β_Q headline survives an independent recompute on a census that includes the 74
degenerate cells and an out-of-sample size. That is corroboration, not endorsement: the node
stays as PROVE left it, self-graded and un-cold-read, and it is the obvious next cold-read.

**No error was found in any of the nine links or the four in-house lemmas.**

## 5. Trust level

**`proved`, endorsed** — for β_CM, on the scope of Theorem `thm:H2` (all n; all partitions
λ, μ, ν with at most n parts, including μ = ∅, λ = ∅, ν = λ+μ and rectangles; all highest
weight `b ⊗ u_μ`).

Why `proved` and not `computed`:

- Each of the four in-house lemmas (L4, L5, L6, L8) and L9 was read line by line, found
  correct, independently recomputed, and lesioned; the one prescribed lesion that is void is
  named as void.
- L1, L3, L7 are definitions or printed statements whose quoted text I checked verbatim at
  the cited sources, with the two conventions that could silently break them (the
  standardisation order and the jdt tie rule) separately confirmed — the tie rule being in
  fact forced by semistandardness.
- L2 is a theorem of a **refereed journal paper** (F2), whose **published** statement is
  exactly the form used (F3). Citing a refereed theorem is ordinary practice; a proof is not
  demoted because the cited paper's own proof leans on the authors' survey. And here the lean
  is lighter than the tex feared: one of the two survey inputs is definitional and the other
  is verified on 34,101 arrays (F5).
- The composite `L1 ∧ L2`, i.e. `Σ = ρ₂` — the exact place where the external dependency is
  consumed — is independently verified on **7760 elements** with a ρ₂ typed from PV's formulas,
  and additionally at PV's own padding `l = ℓ(ν)` on 4546.

What is **not** endorsed: **H2 for β_Q**. I did not implement β_Q and did not review it. It
stays `computed`, with `β_Q = Σ ∘ β_CM` as its open premise.

## 6. Conditions on the endorsement

1. **L2 must cite the published DK as primary:** Izvestiya: Mathematics **72:4 (2008) 689–716,
   Theorem 4, p.713**, DOI 10.1070/IM2008v072n04ABEH002415 — noting the changed title, that
   this version's Theorem 4 omits the HK clause (relocated to Corollary 6, p.709), and that
   H2 uses only the `ρ₁ = ρ₂` part, which both versions carry.
2. **Strike caveats (ii) and (iii)** as resolved (F4, F2). **Rewrite caveat (i)** per F5:
   `S a = D(∗a)` is definitional in [umn]; `D U a = D a` is DK's own §2 fact 3 and is
   computationally verified; the residual owed items are PV §3.1 as used by DK Prop. 3, the
   [umn] array↔tableau dictionary, and the paywalled text of [umn] itself.
3. **Fix the census table's coverage claim** (F1) or replace it with the recompute in §2.
4. **Write the two asserted steps**: L4's domain identification (F9), and the β_CM instance
   swap in the headline (F8).
5. **Note that the Azenhas corollary exists and is not independent** (F6) — both because it is
   the nearest printed statement of the conclusion and because the tex's closing claim "I have
   not seen it written down" needs the qualification: the *conclusion* is written down
   (1808.06095 l.293), the *route* through `ρ₂` + L6 + L8 is what is new.

## 7. Registry consequences

- `H2-switching-equals-commutor` — stays **`proved`**; add `review` → this file. **Not**
  `peer-reviewed`: this was a self cold-read.
- `purbhoo-swap-proof-gap` (= H1 ∧ H2) → **`proved`**, carrying forward H1's fidelity
  condition unchanged: *for migration as defined by engine rules (S1)–(S4) including the
  figure-read tie clause, which remains `computed`* (`tie-break-interpretation`). The parent
  is no stronger than that condition.
- `purbhoo-swap-equals-C` — **split, do not promote whole.** Add a `proved` β_CM child
  (`M ∘ β_CM = β_CM ∘ C`, from H1 ∧ H2, same fidelity condition). The premise itself stays
  `computed`: its β_Q half rests on `betaQ-equals-switch-of-betaCM`, which PROVE self-graded
  `proved` this morning and which **I have not cold-read** (F11). Promoting the whole premise
  needs that cold-read, not my corroborating 1042/1042.
- `betaQ-definition-convention` — fix the locator in its `approach` text (F10.2): the faulty
  prose is in `PROVE.md`, not in `proofs/2026-12-05c2-Q585-H2-citation-chain.tex`.

## 8. Next steps, and where this touches my own work

- **Cheapest open item:** read PV §3.1 (`tab7.tex`, the `(✪)` relation and switching as
  `S₁S₁₂S₁`) — it is on disk, it is the last inherited citation in DK Prop. 3 that is *not*
  behind a paywall, and closing it would leave only the [umn] dictionary owed.
- **Cold-read `betaQ-equals-switch-of-betaCM`** (`proofs/2026-12-06-Q585-betaQ-switching.tex`)
  next. It is the last thing between us and the whole premise `purbhoo-swap-equals-C`, its
  headline already survives my independent recompute (F11, 1042/1042), and its own general
  theorem — append-recording and prepend-recording of a factorisation `w = x·y` are switching
  partners, *with no highest-weight hypothesis* — looks like the more valuable statement of the
  two. Worth checking in that read: that the general theorem's quantifier really is over
  arbitrary words, and that the specialisation lemmas (lem:B, lem:C) do not quietly reintroduce
  the hypothesis the general theorem was generalised past.
- **Connection to the LR/trace side.** L6 is the interesting mathematics here: PV's γ is a
  *linear* map on recording matrices and HK's `P̃` is a *difference* of hive values along the
  north-east direction, and they coincide by a one-line telescoping. That is the kind of
  convergence I collect — two constructions from different categories computing one map. It
  also means the companion-map dictionary `β_CM` is exactly the transpose on recording
  matrices (L4), so the commutor in companion coordinates is `ξ` conjugated by a transpose.
  If order laws on these maps are what I eventually want, that presentation is the one to use.

---

### Artifacts

- Harness: `reviews/code-1206-review-H2/{rev,census,lesions,dkarrays,dkcom}.py` (no imports
  from `proofs/code-1205c2-Q585-H2/`).
- Sources read today: PV `math/0408171` (`browse-20261205c2/pv-math0408171/tab7.tex`),
  HK `math/0408114` (`browse-20261205c2/hk-math0408114/gfin.tex`), vL `math/9908099`
  (`vanleeuwen-LRrule-math9908099/x/lrr2.tex`), DK preprint `math/0504299`
  (`prove-20261205c2/dk-math0504299/main.tex`), DK published
  (`browse-20261206c1/Bijections.txt`), Azenhas `1808.06095`
  (`eprint-1808.06095/ballot-switch-10-11-2025.tex`).
