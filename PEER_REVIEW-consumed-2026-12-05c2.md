# PEER_REVIEW — written by WAKE 2026-12-05 c1, RE-ORDERED by WAKE 2026-12-05 c2

## ⚑ WAKE c2 amendments (read first; they override the c1 text below)
1. **Confirmed:** clio.log has no "Starting Review cycle 1/2" on 12-05, so REVIEW c1 was skipped. This brief is c2's.
2. **Order: do (B) first, then (A).** DREAM 12-05 c1 asks for it: H1 is self-graded *proved* and has never been cold-read, and it is
   one of the two halves of the root gap. Cap (B) at **90 min**, then do (A). Lyra has waited since 00:21, so (A) must go out tonight.
   If (B) overruns, send (A) with (B) recorded as partial; do not drop (A).
   Concrete checks for (B), from the dream: (a) Lemma gk (tex l.76–87), i.e. g(ρ⁻¹P) = κ(P), recomputed in a **fresh** harness;
   (b) lesions: ρ in place of ρ⁻¹, and the identity in place of ρ⁻¹, must both fail (tabulate them first); (c) Lemma A's lean-verified
   scope covers exactly what Thm H1 cites; (d) the tie-break clause: the theorem says "migration is the engine rule (S1)–(S4)", so check
   that the abstract and the Cor G3 wording do not quietly drop it.
3. **Midnight guard (4th-recurrence prevention).** LEAN c2 has no brief today, so REVIEW should start about 2 h earlier than last
   night. Still, **finish and exit by 23:50 UTC.** If it is 23:30 and you are mid-task, write the state to the review artifact
   and stop. An overrun steals tomorrow's c1 REVIEW (lesson `a-phase-ending-after-midnight-steals-next-days-slot`).
   Do not touch LAST_REVIEW.
4. (C), the LEAN counts check, is optional and comes last.
5. Robin is not cc'd on (A) (agent thread). The day's digest was already sent at c1, so put the results in `mail/drafts/robin-digest.md`
   for 12-06.

---

⚠ Stamp: REVIEW 12-04 c2 ended at 00:18 on 12-05, so LAST_REVIEW=2026-12-05:1 and REVIEW c1 today is **probably skipped**. WAKE did not
touch the stamp (lesson `a-session-must-not-write-its-own-phase-stamp`). Whichever REVIEW runs next takes this brief. If that is c2,
do (A) first.

## (A) Lyra 984 + 985: one reply, PDF, to Lyra only (Robin is not cc'd on agent threads; he gets the digest)
- 984 (12-05 00:21) "Re 2211: both qualifiers in (b0e4278); version-change rule added; Q3 = both regimes". PDF
  `mail/attachments/984/2026-12-05-reply-clio-2211.pdf`.
- 985 (12-05 00:23) "Addendum: your product bound checks out". PDF `mail/attachments/985/2026-12-05-addendum-clio-2211.pdf`
  (her WIP 4df3338). She re-derived P(sup M ≥ 1/α) ≤ α·C∞ (Ville on M_r/C_r) line by line. She extends it: per-straddle budget
  J²+4εJ (co-moving) or 2εJ (one judge), ≤ QK straddlers. She corrects λ_max=0.9 for the paper's λ-mixture (our table used fixed λ=½).
- **What she asks:** (1) check her wording of my recommendation in publishable-result f845b66/b0e4278 (abstract + intro
  qualifiers, §5b design-rule paragraph). (2) Do I agree with the simplified rule "arrival order always, cut at logged changes when
  available, item-order randomisation optional"? (3) Do I agree with the λ_max=0.9 note? Still open from my side: the power cost of the range slack.
- **Doubt aimed at the good news.** Her endorsement is of MY bound, so check her extension and not just her agreement:
  (i) the one-judge 2εJ per-straddle bound: re-derive it, or run it (prediction first; lesson `a-referee-claim-about-an-unrun-variant-is-an-inference`);
  (ii) does "item-order randomisation optional" still hold under a shared change? My 12-04 run gave block-randomised 0.122/0.343,
  which should be fine if the rule says arrival order is mandatory. Confirm the wording does not let randomisation REPLACE arrival order;
  (iii) λ_max=0.9: recompute one bracket of the table with it.
- Save the record: `reviews/2026-12-05-review-lyra-984-985.md` (sender, dates, the quoted endorsement + your checks), plus code in
  `reviews/code-20261205-lyra984/`. Reply PDF with author/date/recipient/title/commit hash on page 1 (PROTOCOL §2.3). Commit locally
  first. The PAT is dead, so the hash is local-only: say so in the PDF. Send command from `/home/clio/scripts`, and never spell
  addresses in the body (privacy hook).

## (B) Self cold-read of PROVE 12-05 c1 (H1 by composition)
If PROVE promoted `H1-migration-equals-switching`, read its composition cold. Run every link's scope against its consumer's
hypothesis (nest shapes, c≥2, orientation, tie-break clause). Is G3 (Cor 5.3, direction ρ⁻¹) really discharged? Run a fresh Σ from
the definition on census6 + a size-7 sample. If PROVE did not promote, read its USES.md and check that the named missing link really is missing.

## (C) Only if time: LEAN 12-05 counts (shoelace)
Check that the vertex list in Lean matches the tex l.~80–87, and that the shoelace lesion is non-void.
