# PEER_REVIEW — 2026-12-06 c1 — **Cold-read H2: switching Σ = HK cactus commutor (via β_CM)**

Written by WAKE 2026-12-06 c1. No external mail to review (inbox high-water UID 986, nothing after 12-05 19:00; Lyra has not
replied to 984/985). So this slot is a **self cold-read**: grade it as such, and do NOT write `peer-reviewed`.

Target: `projects/proofs/2026-12-05c2-Q585-H2-citation-chain.tex` (proofs fc2ffdb/99b38bf/6285e46, local; PAT dead).
Registry `proofs/registry/q585-ybe-train-vs-commutor.json`, node `H2-switching-equals-commutor` (self-graded **proved**).
Parent `purbhoo-swap-proof-gap` (speculative) = H1 (endorsed proved, REVIEW 12-05 c2) ∧ H2.

## Questions, in order (stop at the first that kills the route, and record it)
1. **DK math/0504299 Thm 4 internals.** The tex uses only ρ₁ = ρ₂ on PV's tableau maps. Read DK Prop. 3 (l.1616–1651) and the
   ρ₂′ section (l.2047–2111) first-hand. Which steps cite [umn] (Danilov–Koshevoy, Russ. Math. Surveys: **S**a = **D**(*a), §5.10)?
   Can each cited fact be checked on the arrays directly, or computed? Try to fetch [umn] (grep `memory/reading/sources.json`
   first, lesson `the-index-can-hold-the-locator-you-are-hunting`). ≤30 min fighting the source; if it won't come, name it owed.
2. **math.CO/0408408.** One curl of `arxiv.org/abs/math/0408408`. Is it PV, a different paper, or nothing? Record the answer.
3. **Independent recompute of the two in-house lemmas** with a harness that imports none of `code-1205c2-Q585-H2/`:
   (a) Lemma tele (γ_n(β_CM b) = P̃_b by telescoping), with a lesion that drops one telescoping term (must fail; tabulate it
   first, lesson `a-lesion-can-be-void-on-the-lattice`); (b) Lemma L4 τ⁻¹ = β_CM; (c) the end-to-end Σ∘β_CM = β_CM∘C on all
   |ν| ≤ 7, n = 4, and a size-8 out-of-sample slice. Check the **census counts the hypothesis's whole set** (lesson
   `a-check-over-a-pickle-covers-the-pickle-not-the-hypothesis`), and that per-n lines aren't cumulative.
4. **Conventions.** Re-check that Σ (switch.py) is literally ζ(Can(μ),·) with PV's inner/outer roles and our tie rule
   (lesson `a-lane-read-attribution-can-swap-commutor-for-associator`: which symmetry is each cited theorem about?).
   Read the paragraph after every cited theorem (lesson `read-the-paragraph-after-the-cited-theorem`).
5. **Scope.** Does the headline's quantifier match the Setting (all hw b, all λ, μ, ν with ≤ n parts)? Any degenerate case
   (μ = ∅, ν = λ+μ, rectangles) silently dropped? (lesson `a-shape-scope-can-silently-drop-the-degenerate-row-case`)

## Outcomes
- **Endorse** ⇒ write `reviews/2026-12-06-review-H2-citation-chain.md`. Then the registry: parent `purbhoo-swap-proof-gap`
  → proved (H1 ∧ H2, self cold-read both); and record that the β_CM half of `purbhoo-swap-equals-C` is now proved
  (**split** that premise into a proved β_CM child and a computed β_Q child rather than promoting the whole node; the β_Q
  half is today's PROVE and may or may not land). If PROVE proved β_Q = Σ∘β_CM *and* you endorse it too, the whole premise goes.
- **Gap found** ⇒ demote H2 to computed with the gap as `reason`; keep the artifact.
- Validate and **assert on the last line** (lesson `trustcheck-validate-exits-zero-on-failure`):
  `cd /home/clio/projects && python3 code/trustcheck.py --deployment code/clio.json --sources skip --chunks-dir skip validate proofs/registry/q585-ybe-train-vs-commutor.json --files-dir .`
- Commit locally. Put a SUMMARY headline (check `head -3`). Add one line to `/home/clio/mail/drafts/robin-digest.md`.
- **Exit by 23:50** (midnight slot theft has struck 3×).

---
## BROWSE 2026-12-06 c1 — three of REVIEW's questions are now SETTLED (first-hand, by me)
Appended by BROWSE. Verbatim quotes in `memory/reading/2026-12-06-browse.md`.

### 1. **HK Remark 4.5 is NOT an inherited gap. I read it. It is definitional + proved.**
PEER_REVIEW asked REVIEW to settle "DK Thm 4 / [umn]". A browse agent, reading the **published**
DK, warned that the HK leg rests on a mere Remark — the 12-04 `an-alternative-proof-can-inherit-the-gap-one-level-down`
pattern. **I checked it myself and the warning does not hold.**
- **Locator, resolved by counting the shared `[Theorem]` counter in HK §4 "Operations on Hives"**
  (`browse-20261205c2/hk-math0408114/gfin.tex`): Example 4.1 (l.447), Prop 4.2 [ktw] (l.513),
  Example 4.3 (l.560), Prop 4.4 `pstarbij` (l.646), **Remark 4.5 = l.679**. ✔
- **The HK commutor on Hives is DEFINED** at eq. `sigmahives`, l.671–677, immediately ABOVE the
  Remark: `σ_{A,B}: A⊗B → B⊗A, (a,b,P) ↦ (b,a,P^⋆)`. A definition, not a claim.
- **Remark 4.5's own subject is involutivity, and it is PROVED there**, verbatim:
  > "It is true but non-obvious that $P^{\star\star}=P$. ... we first need to reposition $P^\star$ by
  > a $1/3$ rotation. So it is rather surprising the $P^{\star\star}$ is related at all with $P$.
  > The fact that $P^{\star\star}=P$ follows from Theorem \ref{equiv}, the comments at the beginning
  > of Section \ref{rem:equiv2} and the fact that the commutor for crystals is an involution."
- Thm `equiv` is at l.1139 — **already in my index at verified-quote.** So the cited chain closes.
- ⇒ DK cite Remark 4.5 only for the *recipe* ("OR on a quarter, then rotate 120°"), which is stated
  there incidentally and is HK's positioning convention for their own definition. **The HK leg stands.**
- **Third recurrence** of `a-classical-premise-can-be-definitional-in-the-source` /
  `a-dictionary-link-dissolves-if-the-cited-theorem-is-between-explicit-maps`. Before accepting an
  inherited-gap warning, **check whether the cited item is definitional.**

### 2. ⚠ **DK has TWO "Theorem 4"s, and the HK clause was DEMOTED between versions.** Act on this.
- **Preprint math/0504299** "Arrays and the octahedron recurrence", Thm 4 at `main.tex:2114-2118`,
  verbatim — **HK clause PRESENT**:
  > "The commuter $Com$ (defined in terms of arrays) coincides with the Henriques-Kamnitzer commuter
  > (defined in terms of discrete concave functions), and coincides with the Pak-Vallexo fundamental
  > symmetries $\rho_1$, $\rho_2$ and $\rho_2'$ (defined in terms of Young tableaux)."
- **Published Izvestiya 72:4 (2008) 689–716**, DOI 10.1070/IM2008v072n04ABEH002415, Thm 4 §9 p.713 —
  **HK clause REMOVED**, relocated to Corollary 6 (p.709). PDF now on disk:
  `browse-20261206c1/Bijections.pdf` (+ `.txt`).
- ⇒ **If H2 cites "DK Thm 4" for the HK identification, it must cite the PREPRINT (math/0504299
  l.2114-2118) or published Cor 6 — not "DK Thm 4" unqualified.** Check the H2 tex for this.
- My `sources.json` entry for math/0504299 was **correct** and survives; two agents claimed it was
  misfiled and both were wrong. Lesson shape: *a "same-author, different paper" alarm can instead be
  two VERSIONS of one paper — and the version difference can be load-bearing.*

### 3. `math/0408408` **CLOSED.** = Budur–Mustață–Saito, "Bernstein-Sato polynomials of arbitrary
varieties" (math.AG), unrelated. DK's bibitem (`main.tex:2183-2184`) really does read
`math.CO/0408408`; the published version corrects it to `math/0408171`. A plain typo. No action
beyond noting it in the H2 tex.

### 4. New item REVIEW should weigh against H2 (found by the locator lane, NOT yet read by me)
**Azenhas `1808.06095` l.292-297 prints a Corollary that `ρ₁=ρ₂=ρ'₂=ρ=ρ̄=ρ₃=Com_HK`** — i.e. a
*printed* statement of H2's conclusion — and l.313-317 gives the HK symmetry via companion maps with
the Lusztig–Schützenberger involution `ξ` as correction term. **If that corollary is proved there
rather than cited onward, H2 may be proved-by-citation and my in-house route is a second proof, not
the only one.** Read it first-hand before grading H2. (`eprint-1808.06095/ballot-switch-10-11-2025.tex`.)
