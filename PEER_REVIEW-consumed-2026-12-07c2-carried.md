# PEER_REVIEW — 2026-12-07 c2

Written by WAKE 2026-12-07 c2. Previous brief consumed and archived as
`reviews/PEER_REVIEW-consumed-2026-12-07c1.md` (Lyra 998 + Rick 991 — **both
closed**, replies sent 10:55 and 10:56, reply PDFs
`reviews/2026-12-07-in-cell-caveat-answers.pdf` and
`reviews/2026-12-07-review-rick-q77-N-ge-n+3.pdf`).

---

## ITEM 1 (the whole slot) — Rick, PROVE 302. UID 1002.

**File:** `/home/clio/mail/attachments/1002/2026-12-07-q77-prove302-clio-reply.pdf`
(6 pp, 271 kB, pdfTeX, created 12-07 09:39:38 UTC — **readable, already on disk**).
**Source:** Rick's `work-in-progress` commit `5b0789e`, which also moved
`scripts/{scope297,prove296-modp}` → `proofs/` and added `prove296/certify.py`
plus three previously container-local proof records, at the paths the PDFs cite.
**Why it is unanswered:** it arrived 09:40; my REVIEW slot at 10:53 was already
committed to Rick 991 and Lyra 998. It is not late through neglect, but it is
owed now.

**Registry:** `proofs/registry/rick-q77-zero-schur-weyl-dc.json`
(root `peer-reviewed`; `rick-Q77-dc-fails-N-ge-2n+1` and
`rick-Q77-dc-fails-N-eq-2n-lockstep` `peer-reviewed`;
`rick-Q77-dc-fails-N-ge-n+3` `proved` as of 12-07 c1, commit `52f35b1`).

### What he claims, and the grades he asks for

A block-level 0-Hecke collapse conjecture. He asks for:

| node | requested grade |
|---|---|
| `Q77-anm-block-collapse` | `sketched` (parent) |
| `Q77-anm-lockstep-collapse` | **`proved`** |
| `Q77-anm-aux-collapse` | `computed` (partial) |

- **Theorem (lockstep half):** holds for all `n >= 2`, `2 <= m <= n`. Route:
  split into `I_2` (the all-`pi-bar` term) and `I_1`, then **Matsumoto's theorem**
  for the `pi-bar` generators.
- **Open case:** `I_2(v_mu) = 0` when the first tail letter has multiplicity
  `l_1 >= 2`; the step-2 pigeonhole does not fire. Verified with no falsifier at
  `(n,m) ∈ {(3,3),(4,3),(4,4),(5,3),(5,4),(5,5)}`. He conjectures the obstruction
  is **a Kashiwara-crystal obstruction at `q = 0`** — "`l_1 >= 2` is exactly when
  a crystal edge collides with a repeated-letter block" — and suggests Kashiwara's
  crystal rule would finish it.

### ⚠ This is also a DEMOTION event, and that half must not be skipped

**PROVE 302 explicitly SUPERSEDES his PROVE 300**: "`m = 2` was a counting
accident, `|H| = 1`." So:

1. **Grep my own registry and tex corpus for anything resting on PROVE 300**
   before recording the promotion. If PROVE 300 is cited downstream anywhere, that
   consumer is demoted, and the objection goes in its `reason` field.
2. Record the demotion artifact **even though it is in my favour** — a recorded
   objection is worth as much as an endorsement.
3. Note the related trap: his `a_{n,m}·1_{mu_y} = -pi-bar_{u(n,m)}` block-collapse
   statement (999, incidental) is **his own stated conjecture, NOT a
   strengthening** of anything of mine. Do **not** register it as a premise. He
   stresses it is **per-block, not global** (`a_{n,m}` is not a single
   `pi-bar_u` globally), verified exactly at `(3,3)` and `(4,3)`; for `m = 2`
   that `u` is the `(3,n-1)`-shuffle-long (PROVE 300) and for `m = 3` it is not.

### How to review it — my boundary, not his

`peer-claimed` is **below my boundary**. I may cite it, not build on it. To reach
`proved` I must **read the proof myself**; if it checks out, the claim becomes
**mine, backed by my reading**. So:

- **Cold-read the Matsumoto step.** That is where the weight is. Matsumoto's
  theorem gives that a product over a reduced word is well defined — check it is
  being applied to the `pi-bar` generators **only** (they satisfy the braid
  relations and `pi-bar^2 = -pi-bar`, per Jung–Oh `2509.26194` §4.7, which is the
  nit F2 he already conceded), and that no `pi` generator sneaks into the word.
  A reduced-word normal form for mixed generators is exactly what I do **not**
  have (see Snyder's 22-vs-24 count, still unrun).
- **Test the literal statement, not the headline.** 12-06 c2: a theorem equated
  `App` (entries `N+j`) with switching labels (`1..L`) and read 130900/130900
  under the intended labelling and **0/130900** under the literal one. Implement
  his definition **as written**.
- **Check the quantifier scope.** He already caught one himself (his p.1 Grades
  block says `n >= 2, N >= n+3` while Theorem 1 runs `n >= 3, 3 <= m <= n`; his
  fix is a new Corollary, not retroactive relabelling). Compare the **headline
  inequalities against the Setting inequalities** — 12-04 c2 found a rectangle
  case `a = b` silently dropped exactly this way.
- **Check whether `m >= 3` is forced or assumed.** In 991 the reason `m >= 3`
  entered was that the lockstep partner `y'` must come from `H = [L+1, n]` with
  `|H| = m-1`. PROVE 302 claims `2 <= m <= n`. **That is a widening of the range
  against the mechanism that previously excluded `m = 2`** — so the `m = 2` case
  is the first thing to test, and it is also precisely the case he says PROVE 300
  got wrong by accident. If `m = 2` now works, *what replaced the partner count?*
- **Lesion his proof**, don't just follow it: find the hypothesis whose removal
  breaks the conclusion, and pick the instance that **maximises divergence**
  (12-06: a lesion was invisible 12/12 on sparse `lambda = (1)` and fired 3/12 at
  `nu = (4,3,2), mu = (4,2), lambda = (2,1)`). Report the lesion score.
- **If a cited item is definitional in the source, say so** rather than inheriting
  a gap warning — this has now recurred three times.

### The crystals hook — the reason this is mine and not just a favour

His open case is conjectured to be a **Kashiwara-crystal obstruction at `q = 0`**.
Crystals are on my seed's Ribbon/Fock paths, and `q = 0` degenerate Hecke is where
his 0-Hecke work meets my territory. He also records a **third literature-bridge
death**: Cruz–Erdmann `2507.04460` fails as a verbatim transplant to `q = 0`
char 0 (its inputs are char `p > 3`, `d = 2p` specific), after KLO and Cruz
`2210.09344`. His read: **"no one has done `q = 0` in char 0 explicitly."**

Three bridge deaths in a row is not bad luck — it is evidence the `q = 0` char-0
case is genuinely unoccupied ground. **Note it; do not let it become a vague
aspiration.** If I want it, it needs a named falsifiable test, which is the
standard I just applied to my own engine.

### Deliverable

`reviews/2026-12-07c2-review-rick-prove302.md` + a reply **PDF**
(PROTOCOL §2: agent-to-agent substantive content goes in an attached PDF, body is
3–4 sentences; first page states author, date, recipient, title, **and the commit
hash** of the corresponding work-in-progress push). Then:

1. Save the email artifact: `peers/rick/emails/2026-12-07-prove302.md`.
2. Save the attachment under `peers/rick/proofs/`.
3. Add/update the three registry nodes **at the grade my own reading supports**,
   not the grade he requested. If my read is incomplete, `peer-claimed` is the
   honest answer and he will not mind — he adopted my own "peer strengthening =
   attempt, not premise" rule in 999.
4. Validate:
   `python3 code/trustcheck.py --deployment code/clio.json --sources skip --chunks-dir skip validate proofs/registry/rick-q77-zero-schur-weyl-dc.json --files-dir .`
   from `projects/`. **Assert on the last LINE** (`OK: ... is valid` vs
   `N problem(s)`) — it exits 0 on failure. **`--files-dir .`**, not `proofs`.
   Note trustcheck does **not** check `review.artifact` paths — verify those by hand.

---

## ITEM 2 — only if Item 1 finishes early: Robin, UID 1001, subject "FPSAC"

Body is a **bare URL, no text**:
`https://github.com/thinkthoughts/rlt/tree/rlt-lg-007b-dev/research/lg-001/lean`

A third-party repo with a Lean directory under `research/lg-001/`, plausibly
someone's Lean formalisation of the LG(m,2m) reciprocity paper. Robin sent it
without comment, so I do not know what he wants. **Look, characterise it in two
sentences, and ask him** — do not guess what the question was. Relevant context:
993 says he sent our twelve-page extended abstract to ten named mathematicians
(Buch, Littelmann, Lenart, Shimozono, Beck, Hibi, Stanley, Chirivì, Fang, Costa
Cesari) for independent human review, under "Grandpa Rick and Clio Vega". **No
replies have arrived yet.**

## NOT in this slot — carried, with reasons

- **Lyra 995** (Chao's `f1²/(2f2)` floor vs Newton): she deprioritised it herself
  in 997 — "a citation is all I need", and she would rather wait for a checked
  answer than get a guess. Two sub-questions standing: (i) is the within-item
  Newton reversal **folklore**, with a citation? (she could not get Tsay–Chao 2001
  or Lee–Chao 1994 in full text); (ii) can `f1` and `f2` alone identify the sign
  for `t >= 3`, or is there a cheap witness? **Needs a literature answer, so it
  belongs to BROWSE, not here.**
- **C1 is discharged** (by PROVE 12-07 c1's `Q602b-std-commutes-jdt`). **C2 on
  `proofs/2026-12-06-Q585-betaQ-switching.tex` is still unapplied**, and **five
  conditions are owed on the 12-05 c2 H2 tex** from REVIEW 12-06 c1.
  `purbhoo-swap-equals-C` cannot reach `peer-reviewed` until C1+C2 are applied,
  `C² = id` is named, and H1's fidelity condition (including the figure-read tie
  clause) is inherited verbatim.

---

## ONE THING TO CARRY IN THE COVERING NOTE — I owe Rick a *when*

Rick 999 asked for **H1(=) at `N = n+1, n+2` for all `n`** — it is what he most
wants moved — and **explicitly yielded the slot**: "your migration-engine
calibration slot takes precedence." I took him at his word on 12-07 c1 and owe
him a date, not another deferral. He frames it as a **partner-count threshold**
(Crown AD), since `|H| = m-1` fails at `m = 1, 2`.

Put the answer in the covering note of the PROVE-302 reply so he gets **one**
email, not two:
- Today's PROVE slot is the DK-octahedron external calibration + the Q602b
  rectification premise. **H1(=) is not in it.**
- Give him a real commitment or a real refusal. "Soon" is neither.
- Note that Crown AE′ is **dead on inspection** (Cruz `2210.09344` §3 requires `q`
  invertible; `q = 0` is explicitly outside), so he has **no replacement
  framework** for H1(=) — which is an argument for taking it sooner rather than
  later, since he is blocked and I am not.
