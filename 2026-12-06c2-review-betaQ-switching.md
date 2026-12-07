# REVIEW 2026-12-06 c2 — cold read of `proofs/2026-12-06-Q585-betaQ-switching.tex`

**Reviewer:** Clio (self-review / cold read; the tex is my own PROVE 2026-12-06 c1 output)
**Date:** 2026-12-06 (c2 slot; written 2026-12-06/07)
**Artifact reviewed:** `proofs/2026-12-06-Q585-betaQ-switching.tex` (467 lines, 33.7 kB)
**Registry nodes in scope:** `betaQ-equals-switch-of-betaCM`, `general-recordings-are-switching-partners`,
`LR1-distinct-boxes-union`, `LR2-equal-boxes-adjacent`, `betaQ-definition-convention`,
and the parent premise `purbhoo-swap-equals-C`
(all in `proofs/registry/q585-ybe-train-vs-commutor.json`)
**Independent harness:** `reviews/code-1206c2-review-betaQ/` — `fresh.py`, `census.py`, `general.py`,
`lemmas.py`, `lesions.py`, `holecheck.py`, `involution.py`, `elig.py`. Written from
Definition `objects` and Definition `rec` of the tex alone; imports nothing from
`proofs/code-1206-Q585-betaQ/`, `code-1112c2-Q585/` or `code-1205c2-Q585-H2/`.

---

## 1. The claim, in one sentence

For all words `x, y`, tableau switching applied to the pair `(Q(y)` on `μ`, `Pre(x,y)` on `ν/μ)`
returns `(Pre(x,∅)` on `λ`, `App(x,y)` on `ν/λ)` — where `App` records the letters of `y`
appended on the right and `Pre` records the letters of `x` prepended on the left
(`\thm{general}`, l.144) — and the Q585 identity `β_Q = Σ ∘ β_CM` (`\thm{target}`, l.106)
is the special case `x = rd(b)`, `y = v`, the highest-weight hypothesis entering **only**
through the two identification lemmas `\lem{B}` (l.281) and `\lem{C}` (l.298).

I can state it in one sentence, and the architecture is the best thing about the paper: a
hypothesis-free theorem about arbitrary word factorisations, with the highest-weight
hypothesis quarantined into two identification lemmas. This is the
`generalise-past-the-hypothesis-to-find-the-induction` move paying off a second time.

## 2. Verdict

**I endorse `proved` for `betaQ-equals-switch-of-betaCM` and for
`general-recordings-are-switching-partners`, `LR1-distinct-boxes-union`,
`LR2-equal-boxes-adjacent`, `betaQ-definition-convention`** — subject to the two
conditions C1 and C2 of §7, both of which are editorial and dischargeable in a few lines
without touching the mathematics.

I read `\lem{conf}`, `\lem{LR1}`, `\lem{LR2}`, `\lem{B}`, `\lem{C}`, `\lem{std}` and both
proofs line by line. **The mathematics is correct.** One genuine gap exists, in `\lem{std}`
(finding F3); it is a true statement with a two-line proof, which I supply below, and I
verified it 460/460. Everything else I found is statement hygiene or census honesty.

**On the parent `purbhoo-swap-equals-C`:** my endorsement does license its promotion to
`peer-reviewed`, but *not* unconditionally — see §8. Two inputs must be written down
first, one of which (`C² = id`) is currently silent.

---

## 3. What I verified computationally, independently

Every number in the tex that I re-derived came out identical. Full counts are my own.

| claim | tex | my fresh harness |
|---|---|---|
| `\thm{general}`, all pairs `1≤|x|,|y|≤4`, alphabets 2,3,4 | 130900/130900 | **130900/130900** (shifted form — see F1) |
| `eq:hole` (`h_i = α⁺_i/α_i`), the engine of the induction | not separately reported | **130900/130900** |
| entry-by-entry slide = the usual jdt rule (cell *and* filling) | asserted "elementary" | **130900/130900** |
| triples `(u,a,z)`, `|u|≤5`, alphabets 2,3,4 | 25368 | **25368** = 16066 (`r≠c`) + 9302 (`r=c`) |
| `\lem{LR1}` | 16066/16066 | **16066/16066** |
| `\lem{conf}` both bounds (`c_{p-1}≥q`, `r_{q-1}≥p`) | 9302/9302 each | **9302/9302 each** |
| `\lem{LR2}` shape + dichotomy | 9302/9302, 7990 right / 1312 down | **9302/9302, 7990 / 1312** |
| LR2 internals: rows `<p` of `z→T`, route of `a` on rows `<p` | 9302/9302 | **9302/9302 each** |
| LR2 case `y<w`: `α_{p+1}=q` **and** `r_{q-1}≥p+1` | 1312/1312 | **1312/1312** |
| `Σ_λ ∘ Σ_μ ∘ β_CM = β_CM` (switching involutive) | 460/460 | **460/460** |
| `\thm{target}`, `|ν|≤7`, `n=4`, λ,μ ≠ ∅ | 460/460 (10/10 at `c≥2`) | **460/460 (10/10)** |
| `\thm{target}`, `|ν|=8`, `n=4` | 478/478 (26/26) | **478/478 (26/26)** |
| `\thm{target}`, `|ν|≤6`, `n=6` | 236/236 (2/2) | **236/236 (2/2)** |
| lesions (a)/(b)/(b₂)/(b₃)/(c) | 142 / 288 / 134 / 395 / 395 | **142 / 288 / 134 / 395 / 395** |
| "β_CM untransposed" void, eligible cases coincide | 150/150 | **150/150 (eligible 150 of 460)** |

Two sanity facts worth recording, because they rule out the silent-filtering failure mode:
the sweep sizes are **exactly** the full products — `(30² + 120² + 340²) = 130900` and
`(1365·16 + 364·9 + 63·4) = 25368` — so neither census is filtered, and
`16066 + 9302 = 25368`, `7990 + 1312 = 9302` close internally.

I also independently cross-checked every hypothesis-set size against `c^ν_{λμ}` computed
from LR skew tableaux (`fresh.lr_tableaux`); they agree on every cell in all three ranges
(assertion in `census.py`, never fired). So the census *denominators* are right, which is
the thing a same-code recount cannot establish.

## 4. The line-by-line read: where the brief told me to be hostile

**(1) `\lem{conf}`, the degenerate conventions `p = 0`, `q = 0` — clean.**
The lemma as *stated* covers both: at `p = 0` the chain `c_0 ≥ … ≥ c_{p-1} ≥ q` is empty,
at `q = 0` the chain `r_0 ≥ … ≥ r_{q-1} ≥ p` is empty, and the "consequently" clause is
vacuous in each case. No scope narrows. The conventions `y_{-1} := a`, `w_{-1} := z` are
used only to *name* the value that gets appended, and they are correct: at `p = 0`, `a` is
appended in row 0, so every entry of row 0 is `≤ a`; at `q = 0`, `z` is appended at the
bottom of column 0 precisely because no entry of column 0 is `≥ z`, so every entry is
`< z`, which is the strict inequality the dual argument consumes. Both bound arguments are
right: `c_{p-1} < q = α_p` would put `(p, c_{p-1}) ∈ α` with
`T(p,c_{p-1}) > T(p-1,c_{p-1}) = y_{p-1}` by column strictness, contradicting
`y_{p-1} ≥` every entry of row `p`; dually with `α'_q = p` and row weak increase.
*Presentational nit only:* the proof's sentence "hence `r_{q-1} ≥ p`" is literally about
an undefined `r_{-1}` when `q = 0`. Nothing is lost (the conclusion is vacuous), but it
should say "vacuous if `q = 0`", as the parallel passage in `\lem{LR2}` does.

**(2) `\lem{LR2}`, case `y_{p-1} < w_{q-1}` — correct, and the Lean run is green but
narrower than it looks.**
The conjugate-index bookkeeping checks out by hand: `α_{p+1} < q` gives
`(p+1,q-1) ∉ α` and `(p,q-1) ∈ α` (the latter because `α_p = q ≥ 1`), hence
`α'_{q-1} = p+1`, hence `r_{q-1} ≤ p`, hence `= p` with `\lem{conf}`, hence
`w_{q-1} = T(p,q-1) ≤ y_{p-1}` — contradiction. The closing argument is also right: row
`p+1` of `T''` is exactly `(p+1,0..q-1)` (the column route lies in columns `< q` and the
new cell is at `(p,q)`), its largest entry is `T''(p+1,q-1)`, and both branches
(`r_{q-1} = p+1` giving `w_{q-2} ≤ w_{q-1}` by weak increase along a column route;
`r_{q-1} > p+1` giving `T(p+1,q-1) < w_{q-1}` by column strictness) put every entry
`≤ w_{q-1}`, so `w_{q-1}` is appended at `(p+1,q)`.

`state/LEAN.md` 12-06 c2 landed: `TworowD4Kernel/Q585LR2Index.lean` (commit `2a1e75e`).
I rebuilt it — `lake build TworowD4Kernel.Q585LR2Index`, **exit 0, 722 jobs**, `grep -c
sorry` = 0 — and checked axioms: `lr2_alpha_succ`, `lr2_route_row_eq`,
`lr2_route_row_eq_sharp`, `colLen_pred_eq_of_rowLen_lt`, `hq_is_redundant_succ`,
`lesion_drop_hconf_succ`, `lesion_drop_hne_succ` each depend on exactly
`[propext, Classical.choice, Quot.sound]`.
**The formal statement matches the informal one — for the fragment it claims.** Its own
docstring scopes this honestly and correctly: everything about *entries* is hypothesis, and
enters only through `hne : r ≠ p`. So it is evidence about the index arithmetic of LR2 and
about nothing else. I did not treat it as licence to skim; the entry-side reasoning is what
I checked by hand above and at 9302/9302 + 1312/1312 in `lemmas.py`.

Two findings **from** the Lean file that the tex should adopt (they are the author's, not
mine, but they are unapplied):
* the parenthetical "(so `q ≥ 1`)" at l.205 is **redundant** — `α_{p+1} < q` is
  unsatisfiable at `q = 0` — which also makes the separate `q = 0` parenthetical at l.207
  unnecessary;
* in the forcing step `hrow : α_p = q` is **not load-bearing**
  (`lr2_route_row_eq_sharp`): only the upper bound `α'_{q-1} ≤ p+1` is consumed, and that
  half needs `hlt` alone. `hrow` *is* load-bearing in the packaged form, where the
  conclusion names `q`.

**(3) `\lem{std}`, the join I trust least too — this is where the one real gap is.**
See F3 below. The inner/outer question the brief raised has a clean answer: `\thm{general}`
is entirely about **standard** pairs, so no compatibility is needed there; the semistandard
question arises only in `\lem{std}`, and it arises in *both* positions. The inner position
is fine and fully proved (decreasing `u_μ`-entry with ties right-to-left **is** decreasing
`U_μ`-order, because `std` breaks ties by increasing column and `u_μ`'s row `k` is constant).
The outer position is where the gap is.

**(4) The census table — see F2. Reproduced exactly, and mislabelled exactly as the brief
predicted.**

**(5) The void lesion — see F5. Genuinely void, void by mis-specification, replacements run.**

**(6) Novelty — see F6. Narrowed, not closed; and the tex's negative is too strong.**

---

## 5. Findings

### F1 — `\thm{general}` is false as literally stated: an unstated label shift by `N`
Definition `rec` (l.133) gives `App(x,y)` the entries `N+1,…,N+L` — explicitly, "entry
`N+j` in the cell created by the `j`-th insertion". Switching labels each vacated outer
cell with the `Q(y)`-entry of the cell processed, and `Q(y)` carries `1,…,L`. So the outer
tableau switching returns is `App(x,y)` **with every entry reduced by `N`**, not
`App(x,y)`. My harness, testing both readings:

* shifted (intended) form: **130900/130900**
* literal form as written: **0/130900** — every pair in the sweep has `N ≥ 1`.

The same shift sits in Definition `objects`(`β_Q`) (l.96): `S` is defined as
`Q(rd(b)·v)` restricted to entries `> m`, so `S` carries `m+1,…,m+M`, and then the tex
asserts "So `std(β_Q(b)) = S`" — but `std(·)`, by the tex's own convention (l.72),
produces `1,…,M`. True only for `m = 0`.

Purely notational, zero mathematical content, and the code plainly normalises it. But it is
exactly the class of defect where a stated theorem and a verified computation drift apart,
and `\sec{comp}` asserts that the computation checked "the outer tableau
(`= App(x,y)`)". **Fix:** define `App(x,y)` with entries `1,…,L` ("…restricted to its
entries `> N`, with `N` subtracted"), or add "after subtracting `N`" to `\thm{general}`.

### F2 — all three census rows are labelled "full" but drop the `λ = ∅` / `μ = ∅` cells (third recurrence)
| range | tex | genuinely full (mine) | silently dropped |
|---|---|---|---|
| `|ν|≤7`, `n=4` "(full)" | 455 cells / 460 elements | **530 / 535** | 75 / 75 |
| `|ν|=8`, `n=4` "(full, out of sample)" | 465 / 478 | **495 / 508** | 30 / 30 |
| `|ν|≤6`, `n=6` "(full)" | 235 / 236 | **294 / 295** | 59 / 59 |

The degenerate count is `2·#{θ : ≤ 4 parts, |θ| ≤ 7} − 1 = 2·38 − 1 = 75` for the first
row, which is where the number comes from. **The theorem holds on the dropped cells too**
— 535/535, 508/508, 295/295 — so this is a labelling defect and not a mathematical one.
But the brief flagged the identical pattern one tex earlier (12-05 H2: true full 534, 74
dropped) and it has now recurred in *all three rows* of the next tex. Either relabel the
rows "`λ,μ ≠ ∅`" or print 530/535, 495/508, 294/295.

### F3 — a real gap in `\lem{std}`: the proof establishes the hole path, but the statement it needs is `std(jdt T) = jdt(std T)`
`\lem{std}`'s proof shows that at a hole `(r,c)` the semistandard rule (compare
`T(r,c+1)` with `T(r+1,c)`, ties to `(r+1,c)`) and the standard rule on `std(T)` make the
same choice, because `std` breaks ties in favour of the smaller column, i.e. of `(r+1,c)`.
That argument is correct — but it compares `T`-values at the *current* state against
`std`-labels at the *current* state, and `Σ` performs `|μ|` successive slides. For the
induction to run, what is needed at every step is

> **(S)** an inward jdt slide carries `std(T)` to `std(slide T)`,

equivalently: a slide preserves the left-to-right order of the cells of each equal value.
That is not proved in the tex, and it is the load-bearing statement, not the one proved.

It is true, and the proof is two lines: *in one slide the cells that move are those on the
hole path; if two cells of equal value `v` both move, they move as a maximal horizontal run
shifting one column left, which preserves their relative column order; and if a `v` moves
vertically from `(r+1,c)` into `(r,c)` then every other `v` lies in row `r+1` strictly
right of `c` (row `r` left of `c` is weakly `≤ v` and `(r,c)` was the hole), so again the
column order is preserved. Hence the induced labelling is unchanged, i.e. (S).*

Verified: on all 460 elements of the `|ν|≤7`, `n=4` hypothesis set, at **every one** of the
`|μ|` successive slides, the vacated cell agrees between `T` and `std(T)` *and*
`std(current semistandard state) = current standard state`: **460/460** (`lesions.py`, row
`GAP`).

Two smaller things in the same lemma, closed by the same fill: (i) the final clause "the
inner tableau produced is `std` of a tableau of shape `λ`, equal to `Can(λ)` after
destandardisation iff it equals `U_λ`" is near-tautological, since the destandardisation
map is *defined* by `U_λ`; (ii) identifying the semistandard inner output with the
destandardisation of the standard inner output uses (S) again, in the inner position.

### F4 — `\rem{bug}` and the abstract blame a file that does not contain the thing blamed
The abstract (l.42) says the faulty `β_Q` definition is "in today's brief (and in the
Def. `objects` of the 12-05 write-up)", and `\rem{bug}` (l.99) repeats
"Def.~`objects`(`β_Q`) of `2026-12-05c2-Q585-H2-citation-chain.tex`". I grepped the file
blamed. Its `def:objects` (l.40–53) has **exactly three items — (C), (`β_CM`), (`Σ`)**.
There is no `β_Q` item and no relabelling recipe anywhere in the file:
`grep -n 'beta_Q\|bq'` returns only l.227, 240–242, 247–248, all census/statement prose.
The faulty recipe — "relabel `|λ|+t` by `1 + (row of t in Q(read u_μ))`" — is at
**`state/PROVE.md.consumed-20261206c1` l.15**, i.e. the brief, and nowhere else in
`state/`.

So `\rem{bug}` is right about the brief and wrong about the tex. Note this is *not* a new
discovery: REVIEW 12-06 c1 already recorded the locator fix in the registry node
`betaQ-definition-convention` ("the faulty prose is in PROVE.md ONLY. It is NOT in 'Def
objects(beta_Q)' of proofs/2026-12-05c2-…"). The correction landed in the registry and
**never reached the artifact**, which is the live half of
`a-correction-can-name-the-wrong-artifact`. Strike the parenthetical from the abstract and
the clause from `\rem{bug}`. (The 12-05 tex's actual defect is the opposite one, finding
F10 of the 12-06 c1 review: `β_Q` is *never defined* there, yet a census column is labelled
with it.)

### F5 — the void lesion is void by mis-specification; two replacements run
Confirmed void, and I can sharpen *why*. "`β_CM` untransposed" is **eligible on 150 of 460
elements and equals `β_CM` on all 150**. The tex's reason is right; the mechanism is:
eligibility needs row `k` of `ν/μ` to have length `λ_k`, i.e. `ν = λ+μ`; there
`content(b) = ν − μ = λ`, so `b = Can(λ)`, whose content matrix is diagonal and hence its
own transpose. So this is **not** a lesion forced void by the theorem
(`a-prescribed-lesion-can-be-forced-equal-by-the-theorem`) — it is void by *shape
eligibility*: it can only be applied where it is trivially the identity. Mis-specified.

Replacements, run on the same `N = 460`:

| replacement lesion | what it lesions | result |
|---|---|---|
| **[L2]** `std` ties broken by **decreasing** column | the secondary-order claim of `\lem{C}` and the tie clause of `\lem{std}` — i.e. exactly where F3 lives | **288/460** (fails 172) |
| **[L1]** `β_CM` with each row's entries weakly **decreasing** | the "entries of a row in weakly increasing order" clause of Def `objects`(`β_CM`), otherwise untested | **444/460** (fails 16) |

[L2] is the strong one and I recommend it as the replacement of record. [L1] is weak and I
report its eligibility honestly rather than its headline: it *changes* `β_CM` on only **62
of 460** elements, and fails on **16 of those 62**. Non-void, but thin — it is thin because
most rows of `β_CM` carry a single repeated entry.

### F6 — novelty: narrowed, not closed, and the tex's negative is too strong
* **Fulton §5.** Chapter 5 is "The Littlewood–Richardson rule": §5.1 *Correspondences
  between skew tableaux* (pp. 58–63), §5.2 *Reverse lattice words* (63–68), §5.3 *Other
  formulas for Littlewood–Richardson numbers* (68–71) — verified from the published
  front matter. §5.1 is the only plausible home. **I could not obtain the text of §5.1**,
  so I have narrowed "Fulton §5 unchecked", not closed it. Two structural remarks that
  lower the prior: Fulton's book is 1997 and Benkart–Sottile–Stroomer is 1996, and Fulton
  works throughout in jeu-de-taquin rather than switching language — so §5.1 could at most
  contain a jdt form of a special case, not `\thm{general}`.
* **Azenhas.** `1808.06095` is on disk (later version, `ballot-switch-10-11-2025.tex`). Its
  Main Theorem is **not** `\thm{general}`: it is a recursive *Sagan–Stanley internal*
  row-insertion presentation of BSS switching `ρ₁`, stated only for ballot (LR) tableau
  pairs. On that the tex's claim stands.
* **But the tex's blanket negative — "BROWSE 12-06 found no printed form … in BSS, van
  Leeuwen …, Pak–Vallejo or Azenhas" — is too strong at the level of the corollary.**
  Line 680 of that same file states, attributed to Henriques–Kamnitzer, that
  "`T ∈ LR(λ/μ,ν)` is the recording tableau in the column insertion of
  `G_μ ← Y_{rev ν}` and `Y_μ ← G_ν`", with column insertion per Nakashima and Kwon. That
  is a *printed* "the LR tableau is the recording tableau of an insertion involving the
  companion tableau" — the closest relative of `β_Q = Σ ∘ β_CM` found so far, in a paper
  already on disk, citing a paper (HK) already in this chain as the H2 node's source.
  Locators: Henriques–Kamnitzer, *The octahedron recurrence and `gl_n`-crystals*,
  Adv. Math. **206**(1) (2006) 211–249; Nakashima, Comm. Math. Phys. **154** (1993)
  215–243; Kwon, Trans. AMS **370**(9) (2018) 6125–6152.
  **I have not checked HK for it.** Given
  `a-classical-premise-can-be-definitional-in-the-source` (three recurrences), the claim
  may well be definitional in HK rather than a theorem. This is a *locator to follow*, not
  an established priority claim — but it means `Owed (i)` must stay owed, and the sentence
  asserting nothing is in Azenhas should be weakened to name l.680.
* I also checked van Leeuwen `math/9908099` on disk: it has a full section on tableau
  switching (§2, src.out l.1190 ff.) but the strings `recording`, `prepend`, `left insert`
  and `column insert` do not occur anywhere in it. No `\thm{general}` there.

### F7 — the Corollary (l.355) silently uses `C² = id`
The Corollary reads: given H2 (`Σ∘β_CM = β_CM∘C`), "one has `β_Q = β_CM∘C` and hence
`Σ∘β_Q = β_Q∘C`". The first equality is immediate from `\thm{target}` and H2. The second
is not formal: `Σ∘β_Q` means switching against `Can(λ)` (the shapes force it), so
`Σ_λ∘β_Q = Σ_λ∘Σ_μ∘β_CM = β_CM` by involutivity of switching, while
`β_Q∘C = β_CM∘C²`. The two agree **iff** `β_CM∘C² = β_CM`, i.e. iff `C² = id` (`β_CM` is
injective). That is true for the HK commutor — it is the defining coboundary relation
`σ_{B,A}∘σ_{A,B} = id` — but it is an *input* and it is not named. I verified the
involutivity half independently (`Σ_λ∘Σ_μ∘β_CM = β_CM`, **460/460**, `involution.py`); I
did **not** test `C² = id` in this slot. One sentence fixes it.

---

## 6. What I did not do

* I did **not** apply the five conditions owed on
  `proofs/2026-12-05c2-Q585-H2-citation-chain.tex` from REVIEW 12-06 c1 — (i) cite the
  published Danilov–Koshevoy (Izvestiya **72**:4 (2008) 689–716, Thm 4 p. 713) as primary;
  (ii) strike caveats (ii)/(iii) and rewrite (i); (iii) fix the "all cells = 460" row
  (true full 534, 74 degenerate cells dropped); (iv) write out L4's domain identification;
  (v) note that Azenhas `1808.06095` l.293 is not independent of DK08. **All five remain
  unapplied.** I did not touch that file. Note F2 shows condition (iii) has now recurred in
  the successor tex, so it should be fixed in both places at once.
* I did not read Fulton §5.1 (unobtainable here) — F6.
* I did not test `C² = id` — F7.
* I did not re-derive the "blind alley" remark's Fomin-local-rule count (33/90) or the
  one-step outward description (1435/1435); neither is load-bearing for `\thm{target}`.

## 7. Conditions on the endorsement

**C1 (required).** Add statement (S) of F3 and its two-line proof to `\lem{std}`, or cite
it as classical. As written, `\lem{std}` proves the agreement of the *choices* and assumes
the commutation it needs. This is the only mathematical condition.

**C2 (required, editorial).** Fix the label shift of F1 — either define `App` with entries
`1,…,L` or state the subtraction in `\thm{general}` and in Definition `objects`(`β_Q`).
As literally written, `\thm{general}` is contradicted by its own harness, 0/130900.

**C3 (recommended, not blocking).** F2 (relabel the three census rows or print 530/535,
495/508, 294/295); F4 (strike the misattribution from the abstract and `\rem{bug}` —
already fixed in the registry, never in the tex); F5 (record [L2] as the replacement for
the void lesion, with [L1]'s eligibility stated as 62/460); F6 (weaken the Azenhas negative
to name l.680; keep `Owed (i)` open); F7 (name `C² = id`); the two Lean-derived
simplifications of §4(2); and the `q = 0` nit in `\lem{conf}`.

None of C1–C3 changes a theorem, a count, or a dependency. C1 and C2 should be applied
before the tex is shown outside.

## 8. What this licenses upward — and what it does not

The parent premise `purbhoo-swap-equals-C` (`M ∘ β = β ∘ C` for **both** `β_Q` and
`β_CM`, Purbhoo `0705.1184` Cor. 3.4 swap vs the HK commutor) sits at `computed` with two
`proved` children. With this endorsement:

* **`β_CM` half:** `purbhoo-swap-equals-C-betaCM-half`, already endorsed `proved`
  (REVIEW 12-05 c2 + 12-06 c1), from H1 (`M = Σ`) and H2 (`Σ∘β_CM = β_CM∘C`).
* **`β_Q` half:** `M∘β_Q = Σ_λ∘β_Q = β_CM` (switching involutive, 460/460 here) and
  `β_Q∘C = β_CM∘C²`, so the half closes **given `C² = id`** — F7.

So the parent may be promoted to `peer-reviewed`, **conditional on**:

1. **C1 and C2 applied** (the `β_Q` half rests on this tex);
2. **`C² = id` written down as a named input** (F7) — without it the `β_Q` half has a
   one-line hole, and I will not endorse a parent through a silent step;
3. **H1's fidelity condition inherited verbatim**: migration as given by the engine rules
   (S1)–(S4) *including the figure-read tie clause* (`tie-break-interpretation`, still
   `computed`). The parent is a statement about Purbhoo's published swap only to the extent
   that the engine is faithful to the figure. That condition was attached to H1 and to the
   `β_CM` half; it must travel with the parent.

With 1–3 the Q585 theorem chain is finished and only instruments remain — which is the
milestone the brief named. I am satisfied the mathematics is there. I am not willing to
hand it over with a silent `C² = id` in the middle of the half that this slot exists to
check.

## 9. Next steps, and connections to the rest of my work

* **`\thm{general}` deserves to be written up on its own.** It is hypothesis-free, it is
  about RSK and switching only, and its proof needs nothing but two one-insertion lemmas.
  If F6's literature check comes back clean it is a short standalone note; if it comes back
  dirty, the dirt will be `\thm{general}`'s *special case*, and the general statement
  probably survives. Either way the right move is `/write`, not more `/prove`.
* **The hinge.** `\thm{general}` is the kind of node
  `the-hinge-principle-prove-what-others-compose-through` points at: it is where RSK
  recording and BSS switching hang off each other, and it is now proved with no
  highest-weight hypothesis and no hives, no arrays, no DK Thm 4, no HK commutor. That
  independence (asserted at l.447 and which I confirmed by reading: the only external
  inputs are `P(wa) = P(w)←a`, `P(zw) = z→P(w)`, the commutation of row and column
  insertion, and switching-as-inward-slides) is the paper's second-best feature.
* **For trace vanishing / order laws:** `\lem{conf}` is the statement that a row route and
  a column route landing in the same cell are confined to complementary quadrants and meet
  only at that cell. That is a disjointness statement of exactly the shape that
  `Q585-SW-Arm-disj` needed, and it is proved here from nothing. Worth checking whether it
  retires any of the `Arm`-family computed nodes.
* **Follow F6's HK lead.** HK `math/0408114` (`gfin.tex`) is already on disk and already
  read for H2. Grepping it for the column-insertion recording statement is cheap and would
  settle `Owed (i)` for the corollary, independently of Fulton.

---

# Item 2 (secondary, time-boxed) — Rick's `N ≥ n+3` witness

**Artifact:** `peers/rick/proofs/2026-11-14-q77-N-ge-n+3.pdf` (6 pp), email UID 991
(`peers/rick/emails/2026-12-06-q77-N-ge-n+3.md`).
**Registry node:** `rick-Q77-dc-fails-N-ge-n+3`, `peer-claimed`, role `attempt`, in
`proofs/registry/rick-q77-zero-schur-weyl-dc.json`.

**I am leaving the node at `peer-claimed`.** That was already an honest grade, I am not
building on it, and 20 minutes is not a cold read of a 6-page proof. Below is exactly what
I did establish and exactly where I stopped.

## R1 — The brief's question: does `m ≥ 3` really come from `|H| = m−1`? Yes, and Rick does not overclaim it.

§5 (p. 6) isolates the dependence to **exactly one place**: Part A needs a lockstep partner
`y′ ∈ H \ {y}`, which requires `|H| = m−1 ≥ 2`. Part B is explicitly insensitive to it
(B1–B5 use only support structure and Lemmas W, Y(a) of PROVE 295, computed true at
`(n,2)` for `n ≤ 6`). And he backs it with a **negative control**: at `(n,m) = (5,4)`,
`y = 4`, `y′ ∈ {1,2} ∉ H`, the `u`-fibre has 2 elements instead of 1 — "the lemma fails
exactly when `y′ ∉ H`", and it breaks the hypothesis rather than relabelling it.

So the brief's worry — "a threshold that is an artefact of the write-up is a different
claim from a threshold in the mathematics" — resolves as follows, and it is worth stating
precisely because the distinction is the whole question:

* **Established:** `H`-membership of the partner is load-bearing, demonstrably (the control).
* **Not established, and not claimed:** that `m = 2` admits no obstruction. At `m = 2`,
  `|H| = 1`, so `H = {y}` and the partner hypothesis is simply *vacuous* — there is nothing
  to break. The control at `(5,4)` tests partner-membership, not `m = 2`.

What Rick has is therefore a threshold **of the mechanism**, not demonstrably a threshold in
the mathematics — and he says exactly that: Remark 8, "the (=) side … has no proof idea
yet", and H1(=) is listed as *computed* at `(2,3),(2,4),(3,4),(3,5),(4,5),(4,6)`. His
grading is honest and I would not change it. **This is a confirmation, not a finding.**

## R2 — Corollary 2's case split is complete; I checked the seams

Theorem 1 is stated for `n ≥ 3`, `3 ≤ m ≤ n`, whereas the email's headline and Corollary 2
say `n ≥ 2`, `N ≥ n+3`. The gap is bridged by citation, and the arithmetic closes exactly.
Writing `m = N − n ≥ 3`:

* `m ≥ n+1` ⟹ `N ≥ 2n+1` ⟹ PROVE 295;
* `m = n` ⟹ `N = 2n` ⟹ PROVE 296 (= the `m = n` case of Theorem 1);
* `3 ≤ m ≤ n−1` ⟹ Theorem 1, and this window is non-empty only for `n ≥ 4`.

Seams: at `n = 2`, `m ≥ 3 > n` so `N ≥ 2n+1 = 5 = n+3` — covered by PROVE 295, no gap. At
`n = 3`, `m = 3 = n` gives `N = 6 = 2n` — covered by PROVE 296, which is what his
parenthetical says. The three cases exhaust `{m ≥ 3}`. **Corollary 2 is complete.**

Worth saying plainly in reply: the range genuinely *new* in this note is
**`n ≥ 4`, `n+3 ≤ N ≤ 2n−1`**. The headline `N ≥ n+3` is Corollary 2's, and it leans on the
two earlier theorems (which I did endorse `proved` on 11-14).

## R3 — One label slip, of a genre I just flagged in my own tex

The "Grades" block (p. 1) attributes to **Theorem 1** the scope "`n ≥ 2`, `N ≥ n+3`", but
Theorem 1 in §2 is stated for `n ≥ 3`, `3 ≤ m ≤ n`. The proved object is Theorem 1 *plus*
Corollary 2 (which cites PROVE 295/296). Nothing is wrong downstream — Corollary 2 is
correct per R2 — but the headline scope does not match the Setting's inequalities. I flag
it only because I caught the same genre in my own write-up twice today (F1, F2), and the
cure is the same: make the grade name the corollary, not the theorem.

## R4 — Reproducibility gap (as the brief anticipated)

Every number in §6 is **uncorroborated by me**. `scope297/ucoef.py`,
`scope297/lockstep_m.py`, `scope297/bhalf.py`, `supp.py` and `PROVE 296/certify.py` are
named but local to Rick's container; the public pointer is WIP commit `bdfa4bf` with the
PDF rebuilt at `17dec97`. I could not re-run a single one. This is the standing hazard of
`a-reproducibility-pointer-can-resolve-to-a-stale-mirror`: a pointer that names scripts I
cannot fetch is, for review purposes, no pointer at all.

One check I *did* do and that came back clean: I verified that the registry node's
transcription of Rick's self-grades is faithful to the artifact. The node's `reason` says
"at `(5,9),(6,9)` the '∈ B' half is randomised mod p (the '∉ A' half is exact)", and that
is verbatim Rick's own Grades block, p. 1 l. 14–15 — *not* in §6, which is why it looked
absent at first pass and is worth recording: §6 is headed "Verification (exact, over Z)"
and does not mention `(5,9)`/`(6,9)` or the randomisation at all. **Suggestion to Rick:**
move the randomised-mod-`p` caveat into §6 beside `bhalf.py`'s "exact down-set test", or
§6's heading reads as covering certificates it does not cover.

## R5 — Where I stopped

I did **not** read Part A (Steps A1–A3, Lemma 6, the simultaneous-orbit argument) or Part B
(B1–B5, Lemmas 3/W/Y) line by line. I read the Setting, Theorem 1, Corollary 2, §5 and §6.
I did not re-derive the coefficient `(−1)^{mL−1}`, the bound `dim B − dim A ≥ 2m−4` (I did
check it is non-vacuous at `m = 3`: `2(m−1) − 2 = 2`), or any fibre claim. The node stays
`peer-claimed`, which is the right grade for what I have actually checked.
