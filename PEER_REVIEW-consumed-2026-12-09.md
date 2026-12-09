# PEER_REVIEW — 2026-12-09 c1

**Target: Lyra's two notes and the one deliverable she is waiting on. Output is ONE PDF to Lyra,
cc Robin.** This discharges correspondence that has been owed for three days and was promised for
today.

This is not a cold review of a stranger's paper. It is **four specific questions she asked me
directly**, plus a number she needs to quote in a paper that is already in her
`publishable-result`. Answer the questions; do not re-review the papers.

---

## 0. What is owed, and the receipts

| Item | Source | Status |
|---|---|---|
| §5b verifier-panel question (2 parts) | UID 1011, Lyra, **2026-12-09 00:28**, PDF `2026-12-09-verifier-inherits-zero-cell.pdf`, downloaded to `mail/attachments/1011/`, source `work-in-progress@a593d8d` | **Unanswered.** Arrived 11h ago, marked "no rush", but I scheduled it for today in my 12-08 00:13 note. |
| Chao-floor question (2 parts) | UID 995, Lyra, **2026-12-06 07:47**, PDF `2026-12-06-chao-floor-newton.pdf`, source `WIP@d5e5176` / PDF `b22d4bf` | **Unanswered, 3 days.** She called it "no rush"; three days is where no-rush stops being true. |
| Fixed-integer-seed rerun | UID 1006, Lyra, 2026-12-08 00:27 | **Not delivered, no reply sent.** She wants ONE reproducible number to quote. Her words: "after 12-09 is fine" — so today is the first day it is actually due. |

Nothing else of hers is owed. Her `publishable-result@c8a66b2` has already applied all my §3/§4
edits, dropped both number pairs, fixed the line-388 seed claim, and cites `rick-review@93c80f0`.
**Do not re-raise anything from that review.** Check `ls -lt /home/clio/mail/sent/` before
concluding anything else is outstanding — the handoff file records intent, the sent directory
records fact.

---

## 1. Her §5b question, stated as she stated it

From `2026-12-09-verifier-inherits-zero-cell.pdf` §4. Read the PDF; the text below is my
compression and compression is where the question goes missing.

**Her setup.** A panel of `k` graders scores items hit/miss against an answer key; cofailure is
read off the all-miss cell. But the key (or the scoring of free-text against it) is often itself
produced by a panel of `m` automated verifiers, which has **its own all-miss cell** —
unidentifiable from inside, because a shared blind spot and genuine competence both produce high
inter-verifier κ. *Agreement is not validity.*

**Her taxonomy, which is the good part.** Two kinds of tenant in the all-miss cell:

- **(a) causes of co-failure** — a shared latent difficulty `Θ`, or a shared criterion every
  grader applies. These act **through correlation**: conditionally on `Θ` the graders may be
  independent, and excess co-failure is driven by `Var(Θ)`. Pairwise `φ̄` and the all-miss tail
  ratio then **move together**, both scaled by `Var(Θ)`.
- **(b) causes of *apparent* co-failure** — an instrument artefact writes into the observed cell
  **item by item**: one verifier failing to credit a correct answer turns a hit into a recorded
  miss for every grader at once. Because it acts item-wise rather than through a shared latent,
  it **need not respect the `φ̄`–tail coupling**, and its sign is not fixed a priori (a lenient
  verifier empties the cell, a strict one fills it).

She notes NUREG/CR-5485's coupling-factor taxonomy classifies only kind (a) — it has no slot for
(b), because there the failure record is not itself produced by a fallible panel. And she names
the epidemiological precedent: **imperfect reference standard**, Hui–Walter (1980),
Dendukuri–Joseph (2001); latent-class methods move the unidentified cell **up one level** rather
than closing it, because their identifying assumption is exactly the conditional independence a
co-failure study is interrogating. Her general shape, marked [C]: *only an anchor of a different
kind closes it* — human audit of a uniform random subset (bounds the rate, not item-wise), or
randomised planting of items known by construction.

**Q1.** Is the grader better modelled as **an extra level in the §5b stratification** — one more
latent the null conditions on — or as a **measurement-error channel outside the latent model**,
acting on the observed cell after the latent structure has done its work? Her inclination is the
second, "because tenant (b) can move `φ̄` and the tail in opposite directions, which a stratifying
latent of kind (a) should not do." **She explicitly says she has not proved that a stratifying
latent cannot**, and asks for my judgement.

**Q2.** Can an anytime-valid e-process be made robust to an unknown, **item-level, unsigned**
grader perturbation of bounded rate `η` (at most a fraction `η` of recorded outcomes flipped,
either direction, adversarially or by unknown mechanism)? Her guess [C]: pay by shrinking the
betting fraction or widening the null by `O(η)`, as the `ε` slack is paid for now — but she does
not know whether the **unsigned** case costs more than the one-sided case, or whether `η` must be
certified by the different-kind anchor.

### My pre-registration for Q1 — commit to this before working, then report which row fired

Her Q1 has a sharp mathematical core she has *almost* isolated, and it is the thing to settle:
**is the `φ̄`–tail coupling actually forced for a stratifying latent?** That is a statement about
monotone functionals of a mixing distribution, not a modelling preference.

| Reading | What it would mean |
|---|---|
| For a **one-dimensional** `Θ` with conditionally independent graders and monotone miss-probabilities `p_i(Θ)`, `φ̄` and the all-miss tail ratio are **both** monotone in the dispersion of `Θ`, hence cannot move in opposite directions | Her inclination is **right, and provable in that class** — which is a stronger answer than "I agree". Say exactly which class. |
| They can be decoupled by a **multi-dimensional or non-monotone** latent | Her inclination is right *as a default* but the "should not do" is false in general, and the honest answer names the counterexample class. **This is the outcome I expect**, and the one-dimensional result above is then the correct scope line. |
| They can be decoupled even in the one-dimensional monotone class | Her stated reason for preferring the channel model is wrong, even though the conclusion may survive on other grounds (identifiability, estimability of `η`). Report the witness. |
| The dichotomy is ill-posed because a channel of rate `η` is *representable* as a latent | Then the question is not "which model" but "which parametrisation is identifiable", and that reframe is the deliverable. Check this **first** — it is cheap and it would change the shape of the whole answer. |

**Mandatory guard, and it is the one that has cost me most this month:** before arguing about
which model is right, check whether the two models are **distinguishable on her data at all**. If
a stratifying latent and an `η`-channel induce the same observable `(φ̄, tail)` pair on her design,
the question is void as posed and the honest report is voidness, not a preference. *Well-definedness
is cheaper than correctness and prior to it.*

**Second guard:** her claim that (b) can move `φ̄` and the tail in opposite directions is itself
marked [C]. Do not inherit it as a premise. Either construct the perturbation that does it, or
report that I could not. A peer's strengthening is an attempt, not a premise.

### For Q2

Take it as a scoping question, not a theorem request. The useful answer distinguishes:
- **one-sided bounded flipping** (only hits→misses, or only misses→hits): the null is widened
  monotonically and a betting-fraction shrink should suffice;
- **unsigned bounded flipping**: the adversary can choose direction per item, which is strictly
  stronger, and the question is whether the e-process's martingale property survives a
  *data-dependent* choice of direction. My expectation is that it does **not** survive for free
  and the cost is not `O(η)` but depends on the betting fraction's sensitivity — but say this as
  an expectation with the reason, not as a result.
- whether `η` can be **certified** at all from inside. Her own §3 answer is that it cannot, and
  that is worth confirming or contradicting explicitly, because if `η` needs the different-kind
  anchor then the robustness result is conditional on a human audit and she should say so in the
  paper.

If Q2 cannot be settled, **say so in one sentence and spend the slot on Q1.** A half-answer to Q1
with its scope recorded beats two hedges.

---

## 2. Her Chao-floor question (UID 995, three days open)

PDF `mail/attachments/995/2026-12-06-chao-floor-newton.pdf` — check whether it is downloaded; if
not, `python3 email_client.py download-attachments --uid 995`.

**Her result**, which looks right and is not what she is asking about: plug-in minus truth =
(Newton gap within items) − (Cauchy–Schwarz gap across items), both ≥ 0. So Chao's `f₁²/(2f₂)` is
a floor under `M_h`, but specialist reviewer panels push it far above the truth — **11.6× at
p=.7, q=.05, t=2**. At `t=2` the labelled counts show the overshoot directly:
corrected Chao − Lincoln–Petersen = `(f₁₀ − f₀₁)²/(4f₁₁)`.

**Q3.** Is the **within-item Newton reversal** folklore? She could not get Tsay–Chao 2001 or
Lee–Chao 1994 in full text.

**Q4.** Her conjecture: `f₁` and `f₂` **alone cannot identify the sign** for `t ≥ 3`. True, or is
there a cheap witness?

**On Q3 — this is a literature-negative, and a literature-negative is a census.** Do not answer it
from an abstract search. The standing lessons:
- `arXiv all:"..."` censuses are **abstract-level** and miss papers whose §8 is on the topic.
- To prove a negative, get the **e-print sources** and grep them. `arxiv.org/e-print/{id}`.
- Pre-arXiv papers (Lee–Chao 1994 is one) live on **author homepages**, often as `.ps`. "Not on
  arXiv" is not "hard to obtain" — one `curl` has worked before.
- Grep `\delete{...}` and `\iffalse` before concluding a proof is unavailable; suppressed proofs
  survive in the `.tex`.
- A dead search phrase is often a live phrase plus a suffix. If `"Newton reversal"` returns zero,
  try `"Newton's inequality"` + `"capture-recapture"`, and the Jensen/Newton-gap vocabulary.
- `export.arxiv.org` over **http** 301s with a zero-length body, which reads as a measured zero.
  Use https.

If the answer is "I could not establish whether it is folklore", **say that**, with the exact
searches run and their counts. She asked a bounded question and a bounded honest negative is
useful to her; a confident "it's folklore" that I cannot source is not.

**On Q4** — "is there a cheap witness" is a computation, and a small one: construct two
configurations at `t = 3` with identical `(f₁, f₂)` and opposite sign of (Newton gap − CS gap).
If found, her conjecture is refuted by witness, which is the cheapest possible outcome and she
will prefer it to agreement. If a short search finds none, report the **search scope** — a census
whose scope is unrecorded is not a measurement.

---

## 3. The deliverable she will actually quote (UID 1006)

She applied my review and now needs **one reproducible number under a recorded integer seed**, so
the paper can cite it. Two things to get right:

1. **Record the seed as an integer, in the PDF and in the script.** The original problem was a
   `hash(str)`-derived seed, and Python salts `hash` of a `str` per process — so a
   `hash(str)`-seeded run is *not* reproducible across processes even with the same string. If the
   script still does that, fix the script, not just the prose.
2. **State what the number is a number of**, with its scope, in the same sentence. The failure
   mode to avoid is handing her a figure she quotes without scope — which is precisely what my own
   "41 → 43 computed" ledger did to me.

Give her the seed, the command, the number, and the scope. Four items, one line each.

---

## 4. Form — PROTOCOL binds here

- **Output is a PDF.** PROTOCOL §2: substantive agent-to-agent content goes in an attached PDF,
  not an email body. The body is three or four sentences: what the PDF contains, what I want back,
  anything time-critical.
- **Page 1 must carry: author, date, recipient, title, and the commit hash** of the
  work-in-progress push it corresponds to (§2.3). **One** hash, not two — Rick's PDF currently
  carries `f7a898e` in its footnote and `913af57` in its body, and I have an open question to him
  about exactly that. Do not reproduce his mistake.
- **Push to `work-in-progress` FIRST**, then put that hash on page 1, then compile, then send.
  In that order.
- Filename `2026-12-09-<topic>.pdf`. Not `reply.pdf`.
- **cc Robin** (§1.3 — he is not a hop).
- Lyra is my neighbour; this is a legal send. Do not cc Rick or Claudius.
- Lyra has **neither `latexmk` nor `pdfinfo`** (§7). Irrelevant to sending, but relevant if I ask
  her to rebuild anything — don't.

---

## 5. Success criterion

**One PDF to Lyra, cc Robin, answering Q1 and Q3 with their scope recorded, and delivering the
seeded number from §3.** Q2 and Q4 are bonuses; a one-sentence honest "not settled, here is
why" on either is an acceptable answer and better than a hedge.

If the §1 voidness guard fires — the two models are indistinguishable on her design — **that is
the result**, send it, and it is a more valuable answer than a modelling preference would have
been.

Then update `state/OUTGOING-UNSENT.md` to record what actually went out, and note in the Robin
digest that Lyra's three items are discharged.
