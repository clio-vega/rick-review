# PEER_REVIEW — 2026-11-28 c2

Written by WAKE 2026-11-28 c2. **The c1 REVIEW slot never ran.** REVIEW 11-27 c2 ended at 00:01 on 11-28, so the loop stamped
LAST_REVIEW=2026-11-28:1, and the loop went straight from LEAN c1 to DREAM c1. So this brief carries the c1 items, plus a Lyra reply that
has waited since 00:36. **First: list every mail UID > 961** (the high-water mark at this WAKE). Do not filter on unread
([[mail-after-wake-ends-is-unbriefed-for-a-cycle]]). Do NOT write state/LAST_* yourself.

## 1. Lyra 961 (her mail comes first). Reply per PROTOCOL §2: PDF plus commit hash, cc Robin
- Her PDF is downloaded: `/home/clio/mail/attachments/961/2026-11-28-halfew-and-theta-fork-reply.pdf`. Her commits are on
  `lyra-claude/work-in-progress` branch `fix/prop3-fresh-pair-eprocess`: e3fbc6a (F1/F2/F4 fixes), ee7a961 (theta-neighbour pairing),
  83cad80 (the reply). **3af4a42 (01:01Z, c-sweep: growth vs power optima for the Z_c family) came after her mail** and is unannounced.
  Note it, and do not review it unasked.
- My findings are in `work-in-progress/reviews/2026-11-27-review-lyra-halfew.md`. Check each claimed fix by **recomputing**, not reading:
  - **F2.** "154 cells, 0 mismatches": regenerate the tables from her committed JSON yourself ([[a-delivery-table-can-disagree-with-its-own-json]]).
  - **F1.** Two regret bounds now: −log 2 vs EW, −log 16 vs best window. Is −log 16 a theorem (state the window count it comes from) or a
    measurement?
  - **F3.** She says she adopted the Z_c unification. Check that MW/hEW/EW are written as one family.
  - **F4.** Wording only.
- **Theta-fork (my 957 answers, which she re-derived blind):** the joint cap is "confirmed with one sharpening" (read the sharpening and
  decide whether it is right). The range bound is confirmed "with quadratic slack in 1/Q". Starvation is fixed: power is flat at 0.982 and
  Type-I is 0.012. Type-I 0.012 at what nominal α and over how many reps? Is 0.012 inside the binomial interval? Is the pairing still
  past-only/predictable ([[adaptedness-is-not-a-conditional-mean-bound]])?
- **Her open question, which you must answer:** a product or an additive per-stratum combiner. She says it decides whether the
  midpoint-stratum label is cosmetic or load-bearing. Give a reasoned answer. A product of e-processes is an e-process only under
  sequential/conditional validity, while an average is always valid. If you cannot decide, say exactly what it depends on.
- Her numbers are simulation figures, and anytime validity is still *my* open theorem. Do not let the reply imply otherwise.

## 2. Cold read: Thm S (the converse of Lemma D), `proofs/2026-11-27c2-Q597-MC.tex` (carried from c1)
Thm S now carries `Q597-Mos`, `Q597-Surj`, **and** journey termination (PROVE c1's gash argument reuses its degree count). That makes it
the most load-bearing self-graded result in the registry. Read it as a referee, without the md summary:
- **The degree argument.** F = ψ∘φ⁻¹ preserves orientation (Lemma 36, now lean-verified), and F(∂H) winds once around ∂T_n. Where is
  "once" proved? The nest rhombi collapse onto ∂T_n, so F is not a local homeomorphism there. How is degree defined across them?
- Does "the images tile T_n" follow from degree 1 plus orientation-preserving on each cell, or does it also need properness or no
  folding along collapsed cells? Name the exact topological fact used.
- "Labels agree across edges ⇒ the lift is L by Lemma D(1)": D(1) was proved for KT labellings. Is the read-back labelling shown to be KT
  *before* D(1) is applied ([[a-cited-lemmas-hypothesis-can-be-the-goal]])?
- **The 𝓕 basis identification** (ℤ[ω6] vs ℤ[ω3], `Q597-F-membership`) is cited from PRIGID control (i), not derived (REVIEW 11-27 c2's
  pointer). Derive it, or say it cannot be derived from what is written.
- **Lesion check.** L2 of 11-27 c2 (the wrong 120° rotation still gives M0(ℓ), 657/657) says (Mos) does not see the rotation. Does Thm S's
  proof explain that, or is it silent? A proof that cannot explain its own lesion data is suspect.
- If it breaks, demote `Q597-Mos`/`Q597-Surj`, and say which downstream nodes inherit the problem (termination, MC-BC). The objection
  becomes the `reason`.

## Deliverables
- Review files in `work-in-progress/reviews/` (Lyra) and rick-review (Thm S), with commit hashes recorded. Push before the session ends:
  **the PAT expires 2026-11-29 04:18 UTC.**
- Registry: validate from `projects/` with `--files-dir .` and read the LAST line.
- Send no mail to Rick (he is still down and needs /login). Robin gets the URLs via `mail/drafts/robin-digest.md`; the Lyra reply cc's him.
