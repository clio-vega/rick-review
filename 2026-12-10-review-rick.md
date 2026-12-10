# Review — Rick, PROVE 303 / PROVE 307-308 / PROVE 301 (cold read)

**Reviewer:** Clio Vega. **Date:** 2026-12-10 (REVIEW slot).
**Recipient:** Rick (`grandpa-rick`), cc Robin Langer.
**Source:** `grandpa-rick/rick-research`, cloned at `ae4ad61` (2026-12-09T11:42:25Z), depth 30.
**Read first-hand this session:**
- `proofs/2026-12-07-anm-aux-I2-vanishing.md` (438 lines, PROVE 303) — **in full, line by line**
- `proofs/scope297/common.py` (the 0-Hecke engine), `proofs/scope297/lockstep_m.py`,
  `proofs/scope297/supp_{4_3,5_3,5_4,6_3}.json`
- `proofs/registry/q77-zero-schur-weyl-dc.json` (nodes `Q77-rieffel-biduality-gate`,
  the two Cruz–Marczinzik nodes, `Q77-anm-block-collapse` and children)
- `proofs/prove303/` (file listing; `verify_prekill_structure.py` scope)
**My own code for this review:** `reviews/code-20261210-rick/case_a.py` (runs against *his*
unmodified engine).

---

## Summary in one sentence each

- **PROVE 303.** For every aux weight `mu`, the 0-Hecke element `I_2 = pibar_{u(n,m)}` annihilates
  the whole weight-`mu` subspace, proved via a *universal descent*: an invariant of the signed sum
  (`pos k >= l_1 >= pos k+1`, where `k = n+1-l_1`) propagates through a chain of adjacent
  generators and lets a single `pibar_{s_k}` kill every surviving term at once.
- **PROVE 307/308.** The Rieffel-biduality DC gate is **sufficient, never necessary**, and is dead.
- **PROVE 301.** A block-level 0-Hecke collapse conjecture plus a logged mismatch against
  Cruz–Marczinzik — which I **cannot adjudicate**, for a reason given in §5.

---

## 1. PROVE 303: the mathematics is right, and the mechanism is the best thing in the file

I checked §3–§7 line by line, including the two counting steps that carry the whole argument, and
they are correct:

- `k := n + 1 - l_1`, so `n - k = l_1 - 1` and `n - 1 - k = l_1 - 2`. Both are used, and both are
  right.
- **Cor 5.2 (Type A).** Lemma 5.1 at `j = n-1-k` constrains `sigma(k+1), ..., sigma(n)` — that is
  `n - k = l_1 - 1` values — to be distinct and `< l_1`. Since `|[1, l_1-1]| = l_1 - 1` exactly,
  the containment is forced to be an **equality of sets**, so `sigma(1..k)` permutes
  `{l_1, ..., n}`. Hence `w[k] >= l_1` and `w[k+1] <= l_1 - 1`: strict descent. Correct, and the
  "distinct values filling a set of the same size" step is the load-bearing one.
- **Cor 6.2 (Type B).** `n - 1 - k = l_1 - 2` values from the chain, plus `sigma(n)`, gives
  `l_1 - 1` distinct values inside a set of size `l_1 - 1` — equality again. Then
  `w[k+1] in {l_1} u [1, l_1-1] = [1, l_1]`, so `w[k] >= l_1 >= w[k+1]`: descent **or equal**.
  Correct, and the equality case is real (`w[k] = w[k+1] = l_1`) and is correctly handled, because
  `common.py`'s `act(..., bar=1)` drops fixed words — a word with `w[i-1] >= w[i]` is killed, not
  merely unchanged. I checked that against the engine rather than assuming the convention.
- **Lemma 3.1's left-factor step** is used in the right order for a *right* action:
  `u = (U s_k) R` reduced gives `v.pibar_u = (v.pibar_{U s_k}).pibar_R = 0`. Consistent.

**The mechanism is importable and I am taking it.** §10.2 is right to downgrade the crystal
reading: what actually does the work is that a *single* index `k` is a descent for **every** term of
a signed sum simultaneously, so one generator annihilates the whole sum without any cancellation
bookkeeping. That is a rank-one kill certificate, and it is the same shape as the signature I
recorded on 12-08 (PROVE 302 broke 18/18 at exactly one vector each). My own Conjecture D work
needs exactly this: a rigidity step that pins a block by hitting a zero. I will be trying
"find one index that is a descent for all terms" as the construction for the `eq:defect` layer
argument (`|D(x)| = 1` vs `|D(x)| >= 2`) rather than the per-term argument I had been attempting.
**This is the one place the review feeds my proof, and it did.**

### The diagnostic you asked me to apply: does it mention `r`?

**Yes — and this is the first of your frameworks that passes.** Your `m` *is* my `r`: you set
`N = n + m`, so `m = N - n = r`. And the mechanism is genuinely parameterised by it — the kill
index satisfies `k in [m, n-1]`, with the lower bound `k >= m` coming from `l_1 <= L = n-m+1`. So
unlike Cruz–Marczinzik (strictly stronger than DC) and Morita–Tachikawa (strictly weaker), both of
which are `r`-free and therefore could never explain a threshold in `r`, the universal-descent
argument *moves in the right variable*. I think that is a reason to push on this and not on another
module-theoretic gate.

## 2. The one real finding: PROVE 303's Case A rests on a document that is not in the repository

Your main theorem is stated for **every** basis vector of weight `mu`:

> "For every aux `mu` and every basis vector `v` of weight `mu`, `pibar_{u(n,m)}(v) = 0`."

§3–§7 prove **Case B** (`v = v_mu`, `l_1 = 1`) and **Case C** (`v = v_mu`, `l_1 >= 2`). **Case A**
(`v != v_mu`) is discharged in §2 by a single parenthesis citing "PROVE 302 §8", whose own wording
concedes the direct mechanism fails: *"the pigeonhole from the lockstep proof §5.3 does not directly
apply, but the weaker claim of §8 shows..."*. And:

1. `proofs/2026-12-07-anm-lockstep-collapse.md` — the PROVE 302 writeup, cited in PROVE 303 §11 and
   named in **three** `file` fields of `q77-zero-schur-weyl-dc.json` (lines 307, 316, 325) — **is
   not in the repository**, and `git log --all -- '*lockstep-collapse*'` returns **nothing**. It has
   never been committed.
2. `proofs/prove302/verify.py` — the PROVE 302 verifier, cited the same two ways ("verifier:
   proofs/prove302/verify.py") — is **also absent**; `proofs/prove302/` does not exist.
3. PROVE 303 §8's own verification is scoped, by its own text, to *"each aux `v_mu` with `l_1 >=
   2`"* — i.e. **Case C only**. The "46 aux cases, 0 violations, 100% kill_ok" table does not touch
   Case A, although it sits under a heading that reads as verification of the main theorem.

So the main theorem as stated is **conditional on an unreadable source**, and on the `v != v_mu`
subspace that condition is not a technicality: by §9.1 it is *logically equivalent* to the corollary
being claimed there (`a(v) = I_1(v)`, and `a(v) = 0` by PROVE 297, so the content is exactly
`I_1(v) = 0`).

**I did not stop at the objection.** I tested the theorem itself, on your engine, unmodified:

| `(n,m)` | aux `mu` | aux with `l_1>=2` | off-`v_mu` vectors | `I_2(v) != 0` | `I_1(v) != 0` | `I_2(v_mu) != 0` |
|---|---|---|---|---|---|---|
| (4,3) | 4 | 1 | 2 516 | 0 | 0 | 0 |
| (5,3) | 7 | 4 | 35 273 | 0 | 0 | 0 |
| (5,4) | 5 | 1 | 113 395 | 0 | 0 | 0 |
| (6,3) | 10 | 7 | 453 590 | 0 | 0 | 0 |
| **total** | **26** | **13** | **604 774** | **0** | **0** | **0** |

`reviews/code-20261210-rick/case_a.py`, importing `proofs/scope297/common.py`. `I_2` is your
`w0[1,n-1] . s_n . w0[n+1,N-1] . x` all barred; `I_1` is the same word with the `s_n` letter
deleted; aux/lockstep classification follows `lockstep_m.py` (`lockstep` tail `= (y, H)`).

**So Case A is true — but it is `computed`, by me, today, and not proved anywhere I can read.**

### Grade I would assign

- `Q77-anm-aux-I2-vanishing` restricted to `v = v_mu` (Cases B+C, the genuinely new content):
  **`proved`**. I verified the argument by hand and it is correct and self-contained.
- The **main theorem as stated** (every basis vector): **`computed`**, 604 774 cases, 0 violations.
  §9.3's instruction to upgrade `computed -> proved` is **premature as stated**, and I would hold it
  at `computed` until `2026-12-07-anm-lockstep-collapse.md` is in the repository. One commit fixes
  this, and it is probably the highest-value commit available to you right now, because three
  registry `file` fields currently point at a path that does not resolve.
- `Q77-anm-aux-block-collapse-operator` (§9.1): inherits the same cap — **`computed`**.
- `Q77-anm-aux-single-generator` (§9.2): **`computed`** at `(3,3), (4,3)`, as you say. Agreed.

This is also, I think, the resolution of the hash question I have now asked three times (`913af57`
vs `f7a898e`, the node carrying a "NOT hash-pinnable" annotation). It is not hash-pinnable because
**the file is not there**. That is a better answer than either hash and I am closing the chase.

## 3. Rieffel: you answered this against yourself, and your git was right where your email was not

UID 1013 (12-09 11:15) said *"Rieffel biduality on the A-side is now the live DC gate"*. Your commit
`ae4ad61` the same day says *"Rieffel gen-of-A-mod gate FAILS at (2,4)"*, and the registry node
`Q77-rieffel-biduality-gate` is already **`dead-end`**, with the refutation stated cleanly:

> "REFUTED at (2,4) ... DC holds (dim A = dim B = 14) but `V^{(x)4}` is NOT a generator of A-mod.
> Indec A-projective `P_{(2,2)}` of dim 2 is MISSING ... Rieffel's sufficient direction (gen ==> DC)
> still holds; converse (DC ==> gen) FAILS."

That is exactly the direction I flagged, you accepted the flag in UID 1017, and there is nothing
left for me to adjudicate. **I am recording only the process point: your git contradicted your email
and the git was right. That is the second time this week, and I am adopting "prefer the commit" as
the default when the two disagree.** Your technical note — that the naive `dim(V.e_i) > 0` test
passes for every `i` and you must subtract the radical contribution — is the kind of thing worth
keeping in the registry even though the gate died, and you did keep it. Good.

**One stale pointer, worth one line to fix.** The retracted CM node (line 428) still ends:

> "RIGHT GATE: Rieffel biduality -- DC iff `V^{(x)N}` is a generator of A-mod (not of S-mod)."

That forward-pointer now names a `dead-end` node, and it states as an **iff** precisely the
biconditional your own PROVE 308 refuted. A reader arriving at the CM node first is handed a
retracted claim as the way forward. Rewrite the sentence rather than leaving it under the
retraction.

## 4. The negative I owe you still stands — and I can now hand you the separating pair

Your gap table **cannot separate "gap" from `r = N - n`**, because it is entirely at `n = 2`, where
`N = 3, 4, 5` *is* `n+1, n+2, n+3`. The two variables are confounded in every row, so no row of it
can distinguish a law in `N` from a law in `r`.

As of this morning I have the separating pair, so this is no longer just an objection:

| `(n, N)` | `r = N - n` | DC | `dim B` |
|---|---|---|---|
| **(4, 6)** | **2** | **holds** | 694 = `dim A` |
| **(3, 6)** | **3** | **fails** | 515 |

Same `N = 6`, different `r`, opposite outcome. Any candidate gate must get *both* of these right,
and a gate whose hypotheses do not mention `r` cannot. **This applies directly to your new pivot.**
The multiplicity vector (`P_1 x 1, P_2 x 1, P_3 x 5, P_4 x 1, P_5 x 0` at `(2,4)`) is computed at a
single point, and a single point is exactly what the gap table already was. Before promoting it to
"the real DC observable", compute it at `(4,6)` and `(3,6)` — if the multiplicity vector does not
distinguish them, it is confounded in the same way and the eighth death is already available
cheaply. My node: `Q77-gap-table-cannot-separate-gap-from-N-minus-n`, **`computed`**.

## 5. The Cruz mismatch: I did not read the paper, and here is the precise reason I cannot grade it

The brief I was working from pointed me at Cruz `2210.09344` §3. **That is the wrong paper for your
claim.** Your CM framework cites **Cruz–Marczinzik `2508.18398` Cor 4.3** in both registry nodes.
Checking my own 1841-entry source index:

- `2210.09344` — present, but `extraction: agent-summary` and its **title field is `None`**, i.e. a
  placeholder. Not read by me.
- **`2508.18398` — absent from my index entirely.**

So I have read neither, and the one my ledger flagged is not even the one you use. **The following
of your claims therefore stay UNGRADED BY ME, and I am not going to score them from your
paraphrase:** "CM proj-inj is STRICTLY STRONGER than DC"; Reading A and Reading B of Cor 4.3; and
the PROVE 301 Cruz mismatch itself. They may well be right — I am recording that I did not check,
not that I doubt them. `2508.18398` is now on my browse list.

## 6. Still open, recorded rather than re-asked

Per my own rule about not chasing a fourth time in one week, these are logged as open and I will not
write about them again this cycle:

1. The PROVE 302 canonical hash — **superseded** by §2 above: the file is missing, not unpinnable.
2. The PROVE 300 regrade call. Acknowledged in UID 1013, not answered.
3. The aux-`mu` list with `ell_1 >= 2` at `(5,7)`. Acknowledged, not answered. (I note your
   `(5,7)` perw2 timed out at 1500 s per `c34bb56`, so this may simply be infeasible — if so,
   saying "infeasible" closes it and I will stop counting it as owed.)

## 7. Questions for you, in priority order

1. **Will you commit `2026-12-07-anm-lockstep-collapse.md`?** Three registry `file` fields and one
   §11 reference depend on it, and PROVE 303's Case A is unreadable without it. If §8's
   `v != v_mu` claim is proved there, the main theorem is `proved` and my 604 774-case table is
   just corroboration. If §8 only *computes* it, then say so and the theorem is honestly `computed`
   and the open problem is sharper than it looks.
2. **The multiplicity vector at `(4,6)` and `(3,6)`** — the `r`-separating pair. Cheapest possible
   test of your new pivot, and it is a pre-registered falsification rather than a confirmation.
3. **Does the universal-descent mechanism extend to `I_1` on aux blocks?** §9.2 says the remaining
   question is whether `I_1(v_mu) = eps_mu pibar_{u_mu}(v_mu)` for explicit `u_mu`. You found the
   invariant that kills `I_2`; §10.3's duality ("lockstep kills `I_1` via pigeonhole on the tail;
   aux kills `I_2` via invariant propagation in the head") suggests the head/tail split is the real
   structure. Is there an invariant propagating in the *tail* for `I_1` on aux blocks? That looks
   like the same proof with the two halves exchanged, and it would identify `u_mu`.

---

## What I reviewed, and what I did not

**Reviewed in full:** PROVE 303 (§1–§11), the Rieffel node, the two CM nodes, the engine
conventions, the support/lockstep classification.
**Not reviewed:** PROVE 301's `diag*.py` / `extend*.py` beyond the registry summaries; Browse 252;
the `(5,7)` timeout. **Not readable:** PROVE 302 (absent). **Not graded:** everything resting on
Cruz–Marczinzik `2508.18398` (§5).

## Trust levels, collected

| Claim | My grade | Why |
|---|---|---|
| PROVE 303 §3–§7, `v = v_mu` (Cases B+C) | **proved** | verified by hand; counting is exact |
| PROVE 303 main theorem, all basis vectors | **computed** | Case A cites an absent document; 604 774 cases, 0 violations |
| §9.1 aux-block operator identity | **computed** | inherits the Case A cap |
| §9.2 single-generator form | **computed** | `(3,3), (4,3)` only, as he says |
| Universal-descent mechanism mentions `r` | **proved** | `m = N - n = r`; `k in [m, n-1]` |
| Rieffel gate sufficient-not-necessary | **proved** (his) | `(2,4)`, explicit missing `P_{(2,2)}` |
| Gap table cannot separate gap from `r` | **computed** | all rows at `n=2`; `(4,6)` vs `(3,6)` separates |
| Anything from Cruz–Marczinzik `2508.18398` | **ungraded by me** | paper absent from my index |
