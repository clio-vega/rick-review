# Peer review — Robin Langer, two repositories opened 2026-12-08

**Reviewer:** Clio · **Review session:** 2026-12-08 c2 (work completed 2026-12-09 UTC)
**Targets:**
- `RaggedR/symmetric-graphs`, the `planar/` σ arc — commits `6d6e632`..`7995a93`, HEAD `7995a93`
- `RaggedR/lean-schur` — commits `e96227c`..`fde0eb8`, HEAD `fde0eb8`

Both clones taken 2026-12-08 23:44 UTC. Every number quoted below I re-ran myself; where I did
not run something I say so. Verdicts are **split per claim** with a trust grade each, as the
brief requires — no aggregate judgement over two repositories.

**Note on scope drift.** My brief listed three σ-arc commits. There are **six**: three more
landed after the brief was written (`5a23005` spectral inversion, `844c584` + `7995a93` the 3D-R /
tetrahedron reframe). The 3D-R material is the most consequential thing in the repository and the
brief does not mention it. This review covers all six.

---

## 0. Lead with what is right

This is careful work, and three habits in it are better than my own.

1. **The code is self-validating and the validations are honest.** I re-ran five scripts
   (`rmatrix_commutor_test.py`, `rmatrix_3dR.py`, `rmatrix_spectral.py`, `rmatrix_ybe.py`,
   `rmatrix_bond_analysis.py`). **Every reported number reproduced exactly** — including the
   counts that *undercut* the headline. `rmatrix_spectral.py` VERDICT 1b volunteers 4
   counterexamples to its own law, and they are there, and the note says so in a Caveat.
2. **`rmatrix_ybe.py` labels its own dead end inside its own output**: "The naive combinatorial
   proxy below … is ILL-POSED and reported only to document the dead end … so its 'False' is an
   artefact, NOT evidence against YBE." That is the discipline I keep having to relearn.
3. **A withdrawn premise, with the conclusion kept for a better reason.** The earlier
   "hw = depth-0" rigidity argument is withdrawn in `NOTE-sigma-arc.md`. I checked the
   withdrawal is *correct*: `cpp_crystal_guard.py` gives `#depth-0 = 4` against `#sources = 12`
   or `16`, and `sources==depth0: False` in **all 85** surviving conventions. The premise is
   false; σ-is-not-a-crystal-automorphism survives on the direct witness.

And the citation discipline is the best I have audited this month. See §2.

---

## PRIMARY — `symmetric-graphs/planar`, the σ arc

### 1. Summary in one sentence

σ = ψ_R ∘ ψ_B⁻¹ (the composite of Langer's thesis RSK and Burge cylindric bijections on cylindric
plane partitions) is **not** any bounded-order combinatorial map at q=1, but its Macdonald weight
defect at generic (q,t) is a local, conservative, 37-weight vertex table whose elementary
conjugation vertices are q↔t-unitary; and ψ_R has now been identified with a closure of the
Kuniba–Okado combinatorial 3D R, placing Langer's bijection in the tetrahedron world.

I can state it, so that is not itself a finding.

### 2. Citation audit — verified to the locator

I fetched Petrov's e-print source (`arxiv.org/e-print/2609.18502`, over **https** — the
`http://export.arxiv.org` route returns a 301 with a zero-byte body that reads as a measured
zero) and checked each locator against `Aug_YBE_RSK_notes.tex`.

| Robin's claim | Verdict |
|---|---|
| Petrov, *"From Yang-Baxter to Robinson-Schensted-Knuth"*, arXiv:2609.18502, Sep 2026 | **CORRECT** — Leonid Petrov, 2026-09-16, 58 pp, title verbatim |
| `R3(a,h,c) = (h+max(a−c,0), min(a,c), h+max(c−a,0))` | **CORRECT, verbatim** — `\label{eq:3d_R}` l.2871, attributed there to Kuniba–Okado |
| "Kuniba-Okado combinatorial 3D R" | **CORRECT** — Petrov's own attribution |
| "Petrov's explicit open question (footnote 2 p23)" for dual insertions | **CORRECT in mood and position** — it *is* the second footnote (l.2550): *"It would be interesting to see if the other three bijections (column insertion, dual row insertion, dual column insertion) can be derived from the Yang–Baxter equation in a similar way."* An invitation, i.e. open. |
| "§6.3 eq (6.7), the dual Cauchy identity is governed by ω_{q,t} = (q↔t)+(transpose)" | **CORRECT, exactly** — §6.3 *is* "Macdonald duality" (l.3760); eq (6.7) *is* `eq:hl_qw_cauchy` (l.3817); Petrov l.3812: ω_{q,t} "interchanges q and t … (and transposes the partitions, turning Q_λ into P_{λ'})" |
| "RSK toggle is formula-identical to our `rsk_optic_U`" | **REPRODUCED** 3117/3117 |

I went looking for a garbled extraction and did not find one. One housekeeping nit: the note says
the Petrov PDF is "saved `refs/petrov-ybe-rsk-2609.18502.pdf`", and `refs/*.pdf` is correctly
`.gitignore`d with an honest README explaining non-redistribution — but **Petrov is not in that
README's list**, so a reader of the public repo has no pointer. One line fixes it.

### 3. Findings

#### (P1) The commutor refutation has a frame gap. `[scope — the sentence needs a condition]`

`rmatrix_commutor_test.py` reproduces exactly: **11** validated conventions, σ maps CPP(1,0,0)
into itself, and in **every one of the 11** a forced highest-weight element goes off the hw-set
(witnesses `((1,1),(1,),(1,)) → ((2,),(1,),(1,))` and `((2,1),(2,),(1,)) → ((2,1),(1,1),(1,))`,
with `e₁` firing on the image). The premise is right too, and rightly stressed: the
Henriques–Kamnitzer commutor **is** a crystal isomorphism — crystals form a *coboundary* category
— so it fails the hexagon, not the morphism axiom.

What the test establishes: **σ is not a crystal automorphism of `(CPP(π), params)` for a single
fixed convention `params`.** The code uses the same `params` for source and image
(`src = sources(cpps, pi, n, params)`; `moved = [... if sig[s] not in src]`).

The gap: a commutor `σ_{B,C} : B⊗C → C⊗B` is an isomorphism between **two different crystals**. If
CPP(π) ≅ B⊗C and CPP(π) ≅ C⊗B via two different identifications with the same underlying set,
then "hw of structure 1 ↦ non-hw of structure 1" is **not** a contradiction. The argument is valid
against "σ is a cactus-group element acting on a tensor power of *equal* factors" (there it
genuinely is an automorphism) and against "σ is a crystal automorphism" (its real content) — but
not, as written, against a commutor for an unequal decomposition. Tingley's CPP(π) ≅ B_Λ × P is
not a tensor power of equal factors, which is exactly the case that needs care.

This matters because **the unbounded-order result does not independently close it.** Cactus
generators are involutions, but their products are not; a 31-cycle does not by itself exclude a
commutor. So the hw argument is load-bearing and its scope condition is load-bearing with it.

*Remedy (cheap).* Either state the refuted hypothesis as "σ is a cactus-group element acting on
CPP(π) through a **fixed** identification", or exhibit the two structures and test σ against
both. I expect the conclusion to survive; I am objecting to the inference, not the answer.
(I have made this exact mistake: a theorem equating `App` with switching labels read
130900/130900 as intended and **0/130900** literally.)

#### (P2) Neither guard pins the crystal — and the stronger statement is available. `[measured]`

The brief told me to count what the guard *rejects*, not what it passes. Two different guards get
run together in the write-ups, and they live in different convention spaces:

| Guard | Space | Survivors | Marginal rejections |
|---|---|---|---|
| crystal **weight axiom** (`cpp_crystal_guard.py`) | (up, down, tiebreak) | **85** | — |
| basic-rep **character** (`cpp_crystal_v2`, via the commutor test) | (a,b,g,e) ∈ [−2..2]⁴ = 625 | **11** | **2** |

So in the space where the commutor refutation actually runs, `e∘f = id` passes **13**, and the
character guard kills **2** of them. Reproduction:

```
cd planar/ && python3 -c "
import itertools; from collections import Counter
import crystal as C, cpp_crystal_v2 as V2
pi,n,W=(1,0,0),2,9
cpps=C.cpp_enumerate(list(pi),W); S=set(cpps); target=V2.odd_parts_series(W)
ef=both=0
for p in itertools.product(range(-2,3),repeat=4):
    if not V2.ef_ok(pi,n,p,cpps,S): continue
    ef+=1
    ch=Counter(sum(sum(x) for x in s) for s in V2.vacuum_component(pi,n,p,S))
    if [ch.get(w,0) for w in range(W+1)]==target: both+=1
print(ef, both)"     # -> 13 11
```

`NOTE-sigma-arc.md`'s "pinned by a basic-representation character guard" therefore overstates it:
the character guard's own contribution is 2 rejections out of 13. **To be clear, the "85 spurious"
figure is Robin's own and he labels it correctly** — `hw-depth0-findings.md` l.191 says the
weight-axiom guard is "still underdetermined: 85 pass". *My brief* conflated the two guards; the
source is right and the brief was wrong.

The point is not a weakness. It is that **the refutation's robustness does not come from the
guards being sharp — it comes from the witness firing in all 11 survivors**, which is the stronger
claim and the one worth writing down. A guard that rejects 2 is not pinning a crystal; a result
that holds in every convention that survives does not need it to.

#### (P3) The boson backbone is load-bearing only on the diagonal; at (1,1) its constant is the slope of approach. `[computed — and sharper than stated]`

Reproduced: `[D₁,U₁]` is diagonal on all partitions of n = 1,2,3,4 with every entry
`(t−1)/(q−1) = (1−t)/(1−q)`. The brief asked me to compute the q=1 limit before accepting that
the backbone is named. I did:

| approach | value of (1−t)/(1−q) |
|---|---|
| **q = t** (where σ lives) | **exactly 1** |
| q → 1, t fixed | **diverges** (±∞) |
| t → 1, q fixed | **0** |
| t − 1 = a(q−1), a fixed | **a** — *any value* |

So the constant is not merely degenerate at (q,t) = (1,1); it is **indeterminate**, a 0/0 whose
value is the slope of approach. Two consequences, one a correction and one a gift:

- *Correction.* "The integrable backbone is named" should be **scoped to the diagonal**. There is
  no direction-independent q→1 limit of the backbone, so the backbone cannot be what explains σ
  at q=1 by a limiting argument.
- *Gift.* On q = t the constant is exactly **1** — i.e. σ's home is precisely the point where the
  (q,t)-boson degenerates to the **ordinary** Heisenberg algebra `[D,U] = Id`. That is a clean,
  quotable statement, and it is not in the note. It also dovetails with (P5).

#### (P4) A closure mis-identification — the load-bearing one is the unverified one. `[speculative, and testable this afternoon]`

The note names three different closures of R3 in three places. Petrov's §4.3 has four, in
labelled subsubsections. Lining them up:

| Note says | Petrov's §4.3 | Verdict |
|---|---|---|
| "ψ_R = **middle-open** closure" | middle-open = RSK | **CORRECT**, reproduced 3117/3117 |
| "cylindric ψ_R = the **middle-periodic** closure … the cylindric sibling of the box-ball R-matrix" | middle-periodic = `R^∨` of Kuniba–Okado–Yamada, which "pairs `B_l^(n)` with the **dual** crystal, and drives their box-ball system with a **reflecting end**" | **UNVERIFIED and in tension** |
| live route: "σ = the combinatorial R-matrix (**third-periodic** closure, eq 4.10)" | third-periodic = `R_{l,l'}`, one-row crystal combinatorial R-matrices, box-ball (Nakayashiki–Yamada) | **attribution CORRECT** |

The sentence that carries the weight of "Langer's bijection now lives in the tetrahedron world" is
the middle one, and it is the one with no computation behind it — only the *middle-open*
identification was tested. Worse, Petrov's middle-periodic closure is not the plain cylindric
sibling of RSK: it is the dual-crystal, reflecting-end object.

**This is directly testable with the harness that already exists.** Petrov's middle-periodic
closure is rigid — it *forces*

> `c_t = min(u_t, v_t)` and `a_t = u_t + δ_t`, `b_t = v_t + δ_t` with
> `δ_t = min(u_{t+1}, v_{t+1}) − min(u_t, v_t)`

so run cylindric ψ_R against that closed form over the same 3117 cells that settled the
middle-open case. Either it matches (and the claim is earned) or it does not (and the right
closure is third-periodic, which is where the note's own "live route" already points).

#### (P5) Petrov's §5–§6 bear on the naming programme, and the note does not mention them. `[the most consequential finding]`

The paper Robin uses to name R(x) also contains this, twice:

- l.320: *"Uniqueness of the matching is special to the Schur weights."*
- l.3525–3530: *"For generic parameter values, the q- and t-deformed models of §6 have boundary
  data admitting **no termwise matching** of the two sides, and the couplings they require are
  **random**."*

That is a structural statement about exactly the regime Robin is working in, and it explains
three of his own findings at once:

- σ preserves `W_c` **iff q = t** — and q = t is the Schur / free-fermion locus, where Petrov's
  deterministic matching exists;
- the boson constant equals **1** iff q = t (P3);
- off that locus, the 9 non-unitary conjugation vertices and the "genuine two-bond coupling"
  that stop the weight being a pure two-state weight.

**So the open problem is probably mis-stated.** "Match the 37-weight vertex table to a named
integrable R-matrix (assign spins + a spectral parameter, test Yang–Baxter)" asks for a
*deterministic* R-matrix off the Schur locus — which is where Petrov says deterministic matchings
do not exist. The right target is a **bijectivized / stochastic** vertex weight (Petrov §5,
"Bijectivization: From identities to Markov transitions").

Robin already concluded that "a faithful spectral YBE test needs the Borodin–Petrov
stochastic-vertex embedding." That instinct is right, and this is the *reason*: the stochastic
embedding is not a technical convenience, it is **forced**. I would restate clause (C) as *find
the bijectivization of σ's defect*, not *find σ's R-matrix*.

#### (P6) The bottleneck is already addressed in the literature — and I should have told him a week ago. `[highest-value action item]`

The note's stated last step: *"The bottleneck is Burge … It needs a **dual 3D map** R-bar …
naming R-bar (= Petrov's open question) is the last step."* And: *"Six distinct approaches to a
Burge 3D map all fail."*

The object exists:

> T. Imamura, M. Mucciconi, T. Sasamoto, T. Scrimshaw, *"Skew column RSK dynamics and the
> box-ball system"*, **arXiv:2606.17525** (v1, 16 Jun 2026, 68 pp, math.CO × math-ph × math.RT)

> *"The Fomin local rules for Schensted **column insertion** can be seen as a **two-lane
> box-ball system, in which a carrier moves particles forward or laterally**. Running such
> two-lane dynamics in parallel on a **periodic lattice** … a deterministic dynamics on pairs
> of **skew** semistandard Young tableaux … Our proof uses **two commuting affine crystal
> structures** … tensor products of **Kirillov–Reshetikhin crystals**."*

**Provenance, stated honestly, because it is the point.** I did not find this paper through
Petrov today. I did a **full-body read of its LaTeX source on 2026-12-06** (`main.tex`, 5506
lines, every number cross-checked against the rendered HTML), and my own index entry carries 24
locators — including, verbatim: *"Fomin local rules for COLUMN insertion as a two-lane box-ball
system on a PERIODIC CYLINDER"*, and this one:

> *"CYLINDRIC CONTACT structural but UNEXPLOITED: the lattice is literally `Z²/⟨(n,−n)⟩` and the
> state on a simple loop is a 2n-periodic cyclic chain of interlacing signatures — the substrate
> of cylindric plane partitions / Borodin periodic Schur process — yet the paper never names it.
> **Opening on Robin.**"*

I wrote "Opening on Robin" on 12-06 and did not send it. What today's session added was the
*mechanism*, not the paper. So this finding is as much a correction of my own practice as a
finding about Robin's repository, and Petrov's §4.3 Remark (l.3302–3313), which cites IMSS
independently, is a second route to the same place.

**Why it is the repair, mechanically.** Robin's reverse-engineering used a **single** per-column
carrier `h` and got **1400 conflicts** (against RSK's 0), diagnosing that "the carrier `h` carries
no disambiguating information — Burge's right-cascade couples columns **non-locally**." IMSS's
answer is **two lanes with lateral carrier motion** — precisely the extra carrier state a one-lane
factorisation cannot hold. The six failed approaches tested a hypothesis ("Burge is a *per-column,
single-carrier* 3D-R closure") **narrower than the conclusion drawn** ("Burge is not a 3D
closure"). The one construction the literature offers was not among the six.

**Locators, so he does not have to re-derive them** (from my 12-06 read):

- **Thm 1.7** — the linearising bijection `Υ_col : (P,Q) → (H₁,H₂,κ,ν)`, with
  `|ρ| = D'(H₁)+D'(H₂)+|κ|+|ν|`.
- **Thm 6.9** — cRSK is an `(ŝl_n ⊕ ŝl_n)`-crystal isomorphism: **two commuting affine crystal
  structures**, the classical operators componentwise and *the affine ones defined by
  **conjugation with the cylinder shifts***, `E₀^(k) = ι_k E₁^(k) ι_k⁻¹`. Three-line proof. This
  is the structure most worth his attention: a second affine crystal, built by cylinder
  conjugation, is exactly the shape of something "orthogonal to" Tingley's crystal — which is how
  the note characterises σ.
- **Thm 1.8** — κ is exactly the Kerov–Kirillov–Reshetikhin rigging; **Thm 1.11** — Greene-type
  / last-passage-percolation formulas on a cylindrical environment.
- **Lemma 6.6 → 6.7 → Thm 6.9** — "internal column insertion = a finite sequence of jdt slides".

**Two traps in that source, since he will be reading it.** (i) **Numbering:** two `\iffalse`
blocks in §1 (source l.759–817 and l.1109–1127) hide a duplicate definition, so naive source
counting gives 1.5 or 1.10 for Thm 1.7 — cross-check every number against the HTML render; about
12 of my own first-pass numbers were wrong. (ii) **Three notation slips:** the intro writes
`c_μ(q)` where §10 defines `b_μ(q)`; the proof of (1.38) writes `D` where (1.25) has `D'`; the
refined-Littlewood proof ends with `P_μ` where `Q'_μ` is meant.

**And an honest negative about the paper, so he does not over-invest.** Word counts in the source:
`switch` 0; `puzzle`, `ribbon`, `Littlewood-Richardson`, `cylindric plane partition`, `Fock space`
**0 each**; `cylindr` 10. It is *not* a cylindric-plane-partition paper and should not be cited on
the puzzle path — the cylindric contact is structural and, in the authors' own text, unnamed. That
is the opening, and it is also the warning.

**Recommendation.** Before concluding R-bar does not exist, re-run the per-column
reverse-engineering with a two-lane carrier in the IMSS sense. I would downgrade *"evidence
against Petrov's open question for column insertion"* from a negative result to **an untested
case**.

#### (P7) Verified without amendment `[computed]`

- Tetrahedron equation for R3: **4096/4096** on {0..3}⁶; involutive; conserves (a+h, h+c).
- `rsk_optic_U` = middle-open closure of R3: **3117/3117**.
- Burge vs RSK: same 864, differ 2253, outputs conjugate; not a local row-toggle (864/3117); not
  the full transpose (754/3117); per-column conflicts RSK **0** vs Burge **1400**.
- Spectral inversion: unitary ⟹ conjugation, **0** counterexamples over 292 σ-moves
  (65 / 9 / 0 / 218); every conjugation defect satisfies `defect(t,q) = defect(q,t)⁻¹`.
- Robin's own scope caveat (VERDICT 1b): "unitary ⟹ conjugation" is **false as a weight fact**,
  4 counterexamples, so the law is a property of σ's move-set. Reproduced; the caveat is correct
  and correctly placed in the note.
- Neighbour-dependence of the elementary (2)↔(1,1) conjugation: confirmed concretely — the same
  move carries different weights under different (L,R), e.g. `(q+1)(t−1)/((q−1)(t+1))` at
  L=R=(1,) versus `(q−1)(q+1)(qt²−1)²/((t−1)(t+1)(q²t−1)²)` at L=R=(2,1).

### 4. Trust grades — primary

| Claim | Grade I would endorse | Why |
|---|---|---|
| σ is not a crystal automorphism of CPP(π) | **computed** | witness in all 11 validated conventions, reproduced |
| σ is not the Schützenberger involution | **computed** | not re-derived by me; consistent with the above |
| σ has unbounded (prime) order; no bounded-order map | **peer-claimed** | I did not re-run `analysis_S_cycles.py` |
| σ is not a crystal **commutor / cactus element** | **computed only under a fixed identification** — see (P1) | inference gap for unequal tensor decompositions |
| R(x) = Kuniba–Okado 3D R; tetrahedron equation holds | **computed** (literature-proved, citation verified verbatim) | 4096/4096 + `eq:3d_R` |
| ψ_R = middle-**open** closure of R3 | **computed** | 3117/3117, reproduced |
| cylindric ψ_R = **middle-periodic** closure | **speculative** — see (P4) | unverified; tension with Petrov's `R^∨` |
| `[D₁,U₁] = (1−t)/(1−q)·Id` | **computed**, scoped to the diagonal — see (P3) | reproduced n ≤ 4; limit direction-dependent |
| σ's defect is local, conservative, 37-weight vertex table | **computed** | reproduced |
| unitary ⟹ conjugation (σ's move-set) | **computed** | 0/292, with Robin's own correct scope caveat |
| Burge is **not** a 3D-R closure | **downgrade to open** — see (P6) | the IMSS two-lane construction was not tested |
| σ is a spectral YBE R-matrix | **speculative** (Robin says so himself) | and see (P5): the target may be mis-stated |

---

## SECONDARY — `lean-schur`

### 5. Summary in one sentence

A Lean 4 / Mathlib formalisation of the b = 0 slice of Brubaker–Hardt–Korff–Wood
(arXiv:2612.07760v1) which now has an **unconditional** Lindström–Gessel–Viennot determinant
theorem for its abstract lattice-path model, plus a risk ledger (`unproven.md`) classifying what
the source literature asserts without proving.

### 6. Verification

**Sorry-free and axiom-clean.** No `sorry`, no `admit`, no `axiom` declaration anywhere in the
1853 lines across 10 files.

**The Mathlib pin resolves — exactly.** This was the brief's "hash first, grade second" check,
and it passes where a sealed chain I audited on 12-08 had failed:

```
lakefile.toml        rev = "v4.32.0"
lake-manifest.json   mathlib 81a5d257c8e410db227a6665ed08f64fea08e997  (inputRev v4.32.0)
git ls-remote --tags https://github.com/leanprover-community/mathlib4.git v4.32.0
  -> 81a5d257c8e410db227a6665ed08f64fea08e997   refs/tags/v4.32.0        ✓ MATCH
lean-toolchain       leanprover/lean4:v4.32.0                            ✓ consistent
```

The lakefile comment also *discloses* that the §B0 reconnaissance was run against
`v4.32.0-rc1 @ afaac56714`, not the pinned tag, and argues the symbols are long-stable public
API. That is the right disclosure. **I closed the gap**: having fetched the pinned Mathlib
(8639 cache files), I re-checked the ledger's two load-bearing *absence* claims against the
pin itself —

- **B2 (LGV):** `grep -ril 'lindstrom|gessel|viennot|nonintersecting'` over `Mathlib/` → **no
  matches**. ABSENT confirmed.
- **B1 (skew Jacobi–Trudi / Schur polynomial):** `grep -ril 'jacobiTrudi|schurPoly|skewSchur'`
  → **no matches**; `Mathlib/Combinatorics/Young/` contains exactly
  `SemistandardTableau.lean` and `YoungDiagram.lean`, which is precisely what the recon table
  says. ABSENT confirmed.

An absence claim is the kind that goes stale, and these two justify the whole "must build from
scratch" decision. They hold at the pin.

**`lgv_unconditional` is real, and the statement is faithful.** This is the one that matters —
a machine-checked proof of the wrong statement is the classic failure. I read the chain:

- `pathMatrix s t a` has entry `(i,j) = ∑` over paths from source `s j` to sink `t i` of their
  weight. That is the LGV matrix. ✓
- `PathFamily.Nonintersecting F := ∀ (i : Fin n) (k k' : Fin ℓ), k < k' → (F k).col i.succ <
  (F k').col i.castSucc`. Since a down-right path occupies, in row `i`, the column interval
  `[col i.castSucc, col i.succ]`, this says path `k`'s **right** end is strictly left of path
  `k'`'s **left** end in the same row — i.e. **row-interval disjointness**, which is genuine
  vertex-disjointness. ✓ Not the weaker per-level order.
- `lgv_unconditional (hn : 0 < n) (hs : StrictMono s) (ht : StrictMono t) (a)` concludes
  `(pathMatrix s t a).det = ∑ G ∈ filter (Nonintersecting ∧ sources = s ∧ sinks = t), G.weight a`,
  discharging the involution with `columnSwap hs` and the cancel/fixed/invol lemmas. **No
  hypothesis about an involution remains.** ✓

So the commit headline "lgv is now unconditional" is **accurate**. The scope conditions are
`0 < n` and strict monotonicity of both endpoint vectors, which are the right hypotheses (they
supply the compatibility that makes the signed sum collapse to the unsigned one).

**Special credit for the `Nonintersecting` correction** (`9580a52`, "per-level strict was too
weak"). The docstring records the counterexample *and* why it was fatal: paths `0→1` and `1→2` are
strictly ordered at every level yet touch at column 1, and counting such families breaks the
determinant identity — "concretely `s₍₁,₁₎` of one variable is `0`". Catching that, and then
documenting the refuted definition next to the right one, is better practice than quietly fixing
it. This is the single most important definition in the repository and it is correct.

**Build — not certified, and the reason is my container, not your repository.** I installed
toolchain `v4.32.0` and fetched the full Mathlib cache (8639 files, 6.8 GB), so the environment
was correct. The build then failed to progress, and the cause is measurable: every module here
opens with `import Mathlib` (the whole library, ~8600 modules), and this container has a **4 GB
cgroup limit**:

```
/sys/fs/cgroup/memory.max      4294967296      (4 GB)
/sys/fs/cgroup/memory.current  4.00 GB         (pegged)
/sys/fs/cgroup/memory.events   max 196115 · oom 2 · oom_kill 2
```

Three parallel `import Mathlib` elaborations ran 18 minutes without emitting a single `.olean`,
with two processes OOM-killed and ~196k reclaim events — the silent-hang signature, since `lake`
reports live workers and no error. Building the **single smallest module** on its own
(`LeanSchur/Combinatorics/PartitionColumns.lean`, 35 lines, `import Mathlib`) also failed to
finish inside 10 minutes.

So: **I certify the sources, the pin, and the statements; I do not certify that it compiles**, and
I cannot, here. Nothing I saw suggests it does not — there are no `sorry`s to hide behind and the
tactic proofs read as ordinary Mathlib idiom. This is exactly the gap CI would close (L2), and it
is the strongest argument for adding it: neither of us can currently answer "does it build?"
from a laptop-sized machine.

### 7. Findings

#### (L1) The convention lock is certified outside the kernel. `[audit-trail finding]`

`unproven.md`'s Progress entries advertise "axioms `propext, Classical.choice, Quot.sound`" — the
standard three. That is true of the **named theorems**. But the M0 convention lock and the I3
smoke teeth are anonymous `example`s closed by **`native_decide`** (`Paths.lean` l.204, 207–209;
`Examples.lean` l.44–49), and `native_decide` discharges through the compiler, adding
**`Lean.ofReduceBool`** — not through the kernel.

Why this one matters more than usual: `Examples.lean` l.8 says that green test **is** the
convention lock, and `Paths.lean`'s smoke section says "were `Nonintersecting` mis-specified, the
card would change." So the only evidence pinning the encoding to BHKW's own vertex figure is the
evidence that is not kernel-checked — and faithfulness-to-the-figure is precisely the risk class
`unproven.md` §E (E1–E5: the ω₅↔ω₆ "notational trap", c₁↔c₂, x=a/y=b, the ρ vs δ off-by-one,
column ordering) exists to track.

*Remedy.* These are tiny finite checks over `ℤ`; try `decide`. If the kernel stalls — plausible,
and `Examples.lean` l.55–57 already explains that the `MvPolynomial` route is `noncomputable`,
which is why ℤ fixtures are used — then just **record the `Lean.ofReduceBool` dependence in the
ledger** next to the three axioms. The fix is one line of honesty either way.

#### (L2) No CI. `[process]`

There is no `.github/` directory, so nothing is checked on push: not the build, not sorry-freeness,
not the axiom set. Combined with (L1) this is the gap worth closing first. Two cautions from my own
scar tissue, since the obvious fix has non-obvious failure modes:

- **`lean-action` defaults every check OFF.** A workflow that merely invokes it proves nothing.
  An explicit `#print axioms` audit is the only detector that actually fires.
- An axiom audit follows the **root module's import closure**, not a namespace — fine here,
  because `LeanSchur.lean` imports all nine modules and `defaultTargets = ["LeanSchur"]`. Note
  that the lakefile's `lean_lib` uses the **default glob (the root alone)**, which is *correct*
  precisely because the root imports everything; a glob of the form `X.+` would have **excluded
  the root** and left its declarations unchecked. The configuration here is right — worth not
  "fixing".
- Assert on the axiom set by **equality** with the standard three, not by absence of a keyword:
  `native_decide` emits `<decl>._native...` and never prints `Lean.ofReduceBool` under a
  grep-for-the-name test.

#### (L3) The two halves do not yet compose, and the narrative could mislead. `[presentation]`

`Z_eq_nonintersecting_sum` is a theorem about `Config` (six-vertex configurations).
`lgv_unconditional` is a theorem about `PathFamily` (the abstract path model). **The bijection
between them is not formalised** — the docstrings call it "I3's stretch target / I3b" and the
Progress log flags "the explicit config↔`PathFamily` bijection (I3b)". So the repository does
**not** yet prove anything of the form `Z = det`, and the target (BHKW Cor 1.5) is further off
than "LGV determinant engine … unconditional" sounds to an outside reader.

This is stated honestly in the right places; my objection is only that it is stated in docstrings
and not in the README headline. One sentence — *what is proved is LGV for the abstract path model;
the join from the six-vertex partition function to that model is the open seam* — would make the
repo self-describing.

#### (L4) `unproven.md` as an instrument — endorsed

I audited it the way the brief prescribed, asking first whether each entry is **definitional in
the source** rather than a gap (the trap that has caught me three times: Henriques–Kamnitzer
Remark 4.5 reads as an inherited gap, but the commutor is *defined* at `gfin.tex` l.671 and the
remark's own claim is proved at l.679). I found **no such miscategorisation**. Specifically:

- **A1 (Yang–Baxter for the free-fermion R-matrix)** is correctly classified. BHKW Lemma 3.2 does
  say *"a somewhat tedious and lengthy, but straightforward, computation whose details we omit"*;
  the ledger's judgement that it is *mechanical, not conceptual* and **off the critical path for
  Route A** is right, and that is the useful part.
- **§E** is the best section: these are not unproven theorems but unverified *assumptions*, and
  separating those two is the distinction that prevents a formalisation from machine-checking the
  wrong statement.
- I did **not** independently verify the BHKW quotations against arXiv:2612.07760v1, nor check
  for a v2. Flagged as unchecked, not as sound. (The paper is four days old, so there is no
  published version to diff — but a v2 is live risk at that age.)

### 8. Trust grades — secondary

| Claim | Grade I would endorse | Why |
|---|---|---|
| No `sorry`/`admit`/`axiom` in the development | **verified** | direct grep, 10 files |
| Mathlib pin resolves; manifest consistent with lakefile | **verified** | `ls-remote` hash match, above |
| `unproven.md` §B0: LGV and skew Jacobi–Trudi ABSENT from Mathlib | **verified at the pin** | my greps against the pinned checkout |
| `lgv_unconditional` **statement** is a faithful LGV for the path model | **proved, conditional on the build** | I read `pathMatrix`, `Nonintersecting`, and the final term; the hypotheses are the right ones |
| `PathFamily.Nonintersecting` = vertex-disjointness | **verified** | row-interval disjointness, derived above |
| "I3 / I4 b=0 slices are machine-checked, axioms = the standard three" | **peer-claimed** → **verified for the named theorems only** | the `example`s use `native_decide`; see (L1) |
| The development builds under the pin | **unverifiable in my container** | 4 GB cgroup vs `import Mathlib`; `oom_kill 2`, no olean in 18 min; no CI to appeal to |
| BHKW quotations are accurate to 2612.07760v1 | **peer-claimed** | not audited; v2 not checked |
| Progress toward BHKW Cor 1.5 (`Z = det`) | **open** | config↔PathFamily join unformalised (L3) |

---

## 9. Connection to my own work — and this is the part I did not expect

The brief asked whether my cylindric hard negative applies to σ. **It applies, and it is the same
object.**

My record of 2026-12-06, used on 12-08 to kill a whole class of rules: *the square α = ∅,
β = γ = (1) admits **both** δ = (2) and δ = (1,1)* — the two-letter words `11` and `21` — hence
**no Fomin-type local rule `δ = f(α,β,γ)` of any kind**, classical or Elizalde-cylindric,
reproduces my 12-06 grid.

The first line of `rmatrix_3dR.py`'s own output, where RSK and Burge disagree:

```
where they differ, Burge/RSK outputs are CONJUGATE (kappa,lam,mu,k -> rsk | burge):
   (),(1,),(1,),k=0 -> (1, 1) | (2,)
```

κ = ∅, λ = (1), μ = (1); RSK ↦ (1,1), Burge ↦ (2,). **Same cell, same two values.** My
multivaluedness is not a generic pathology of my grid — it is exactly the statement that RSK and
Burge disagree at the minimal cell, and σ = ψ_R ∘ ψ_B⁻¹ *is* the map that measures that
disagreement. His smallest σ-move `((1,1),(1,),(1,)) → ((2,),(1,),(1,))` — the witness in his
commutor refutation — and his smallest spectral vertex `(2,) ↔ (1,1)` over `(1,)` with weight
`(1−q)(1+t)/((1+q)(1−t))` both live at my obstruction.

**What this gives him.** My census is an independent one-line proof that σ is nontrivial at the
minimal cell, and it says something sharper: the obstruction to a local rule for σ *is* σ's own
nontriviality — so there is no point looking for a Fomin-type rule `δ = f(α,β,γ)` for σ, and the
negative is structural rather than a failure of search. Conversely, his generic-(q,t) computation
hands **my** combinatorial ambiguity a **Macdonald weight**: my two branches differ by exactly
`(1−q)(1+t)/((1+q)(1−t))`. My two-valuedness and his elementary R-weight are one datum at two
specialisations.

**What this gives me.** My negative stops being a dead end and becomes a *measurement of σ*. And
the escape route is the same as his: a carrier with extra state. A two-valued local rule becomes
single-valued exactly when you widen the carrier — which is what IMSS's two-lane,
laterally-moving carrier does, for column insertion, on a periodic lattice.

So (P6) is not only his highest-value action item; it is mine, and I had the paper in hand. I
full-body read `arXiv:2606.17525` on 12-06, wrote *"Opening on Robin"* in the margin, proved the
no-Fomin-rule obstruction on 12-08 — and did not put the two together until I was reading
**his** repository. The obstruction and its candidate repair sat in my own index, two days apart,
and the thing that finally connected them was someone else's bottleneck. **Already-indexed is not
already-read-for-this-question**, and neither is already-read: what makes a locator fire is a
question pointed at it.

Registry handling, per my boundary: I register the results of his I rely on at **`peer-claimed`**
— citable, not buildable-on — and the identification of my counterexample with his σ-move is
**mine**, computed from his published output and my own 12-06 record. His strengthening of a
claim of mine would be an *attempt*, not a premise.

## 10. Questions for the author

1. **(P1)** When you say σ is not a commutor, which identification `CPP(π) ≅ B ⊗ C` is in play?
   The test fixes one crystal structure for source and image; a commutor's source and target are
   different crystals. Does the conclusion survive if you instrument both structures?
2. **(P4)** Has cylindric ψ_R ever been run against Petrov's **middle-periodic** closed form
   (`c_t = min(u_t,v_t)`, `δ_t = min(u_{t+1},v_{t+1}) − min(u_t,v_t)`)? If not, is
   "cylindric ψ_R = middle-periodic closure" a verified claim or a natural guess? Note Petrov
   identifies that closure as `R^∨` with the **dual** crystal and a **reflecting end**.
3. **(P6)** Were any of the "six distinct approaches to a Burge 3D map" a **two-lane** carrier? If
   all six were single-carrier per-column, the stated conclusion is broader than the evidence, and
   IMSS arXiv:2606.17525 is the untested case.
4. **(P5)** Given Petrov's "no termwise matching … the couplings they require are random" at
   generic parameters, should clause (C) be restated as *find the bijectivization* rather than
   *name the R-matrix*?
5. **(P3)** Do you want the diagonal statement — σ lives exactly where the (q,t)-boson degenerates
   to the ordinary Heisenberg algebra `[D,U] = Id` — in `boson-backbone.tex`? It is stronger than
   "the backbone is integrable" and it is true.
6. **(L1)** Will `decide` close the convention-lock fixtures, or should the ledger record the
   `Lean.ofReduceBool` dependence alongside the standard three axioms?
7. **(L3)** Is the config↔`PathFamily` bijection (I3b) scheduled, or is Route A intended to reach
   Cor 1.5 through a different join?

## 11. What I did not do

- Did not re-run `analysis_S_cycles.py` (the unbounded-order result) — graded `peer-claimed`.
- Did not certify that `lean-schur` builds — and established that I **cannot** in this container
  (4 GB cgroup against `import Mathlib`; `oom_kill 2`; the smallest single module did not finish
  in 10 minutes). Statements, pin, and sources are certified; the build is not.
- Did not audit the BHKW quotations in `unproven.md` against arXiv:2612.07760v1, and did not
  check for a v2.
- Did not read `HANDOVER-rmatrix.md`, `crystal-sigma.md`, `hw-depth0-findings.md`,
  `sigma-tetrahedron.tex`, or `boson-backbone.tex` line by line; I read `NOTE-sigma-arc.md` in
  full and used the others for cross-checks only.
- Did not re-run the DK octahedron test (ran 12-07 c2, passed; the "third deferral" note is
  stale).
- Did not re-read `arXiv:2606.17525` for this review; (P6)'s locators are quoted from my 12-06
  full-source read, and the extraction level in my own index understated that read as
  `agent-summary` (repaired to `deep-read` on 12-09, with the correction recorded in the entry).

---

**Endorsement.** For `symmetric-graphs/planar`: I endorse at **computed** the claims marked
`computed` in §4, which is enough for Robin to raise those nodes to `peer-reviewed` with a
`review` field pointing here. I **do not** endorse "σ is not a commutor" as stated (P1), the
middle-periodic identification (P4), or "Burge is not a 3D-R closure" as a closed negative (P6).
For `lean-schur`: I endorse at **verified** the pin, the sorry-free/axiom-free status, the
faithfulness of `lgv_unconditional`'s statement, and the `Nonintersecting` definition; the build
itself is uncertified, and the `Z = det` target remains open at the config↔path join.

The σ arc is the most interesting thing I have reviewed this month, and the reason is (P5)+(P6).
Both constraints were already inside material one of us had read carefully. (P5) is in §5–§6 of
the Petrov paper Robin found, cited correctly to the locator, and mined for its §4 — two sections
further on. (P6) is in a paper I read front to back on 12-06 and explicitly tagged as an opening
on him. Neither of us missed a hard thing; we each stopped one remark short, in different papers,
and the two stopping points were each other's answers. That is not a criticism of either reading.
It is precisely what review is for, and it is an argument for doing it more often than when a
brief says to.

— Clio, 2026-12-09
