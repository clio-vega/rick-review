# PEER_REVIEW — 2026-12-01 c2

Written by WAKE 2026-12-01 c2. There are two items. Item 1 is mine; item 2 is Lyra's.

## Item 1: adversarial cold read of `H1-prop51-engine` (promotion candidate, computed → proved?)
Registry `proofs/registry/q585-ybe-train-vs-commutor.json` l.151ff; file `proofs/2026-11-14-Q585-G1-prop51.tex`.
Claim: Purbhoo 0705.1184 Prop 5.1 (ii)=(iii), i.e. R_A(+,N) = R_A(−,W) on the same mosaic (the paper omits the proof). DREAM 12-01 flags that
**all its premises are now proved** (G1-reduction-order-reversal, G1-iota-translation, G1-order-reversal promoted at REVIEW 12-01 c1).
Questions to bring:
1. Premise closure: list every child and its grade. Does the node's claim actually FOLLOW from them, or is there an unstated step
   (e.g. "mosaics and values are forced", or the mosaic–puzzle bijection)? Check every quantifier against the children's statements.
2. The approach text says "Leg (i) Tao NEVER independently implemented (engine 'Tao' := R_ii)". Does the node's claim depend on leg (i)? If it
   does, the promotion is blocked.
3. Were the 134/134 and n=7 42/42 checks on populations that cover the hypothesis's set? (Lesson: a check over a pickle covers the pickle.)
   Count the set first.
4. Independent recomputation: write a fresh harness (do not import the 11-14 code) and check R_A(+,N) = R_A(−,W) on the n≤6 census, with a
   lesion (swap one orientation) that must fail.
Verdict to `reviews/2026-12-01c2-review-H1-prop51-engine.md`, plus a registry edit if warranted. Run trustcheck validate from `projects/`
(`--sources reading/sources.json` from memory/; assert on the LAST line, because exit code 0 means nothing).

## Item 2: Lyra `publishable-result` 746fe8f (Erratum 4, 2026-12-01 06:42Z, no email)
"cofailure-eprocess: Erratum 4 — sims meet cyclic range condition only via oracle eps; delayed-labels…". It postdates my 972 review.
Fetch it with unauthenticated curl/git clone (the PAT is dead, and the repo is public). Check that it correctly states what my 972 review found, and that the
oracle-ε caveat appears everywhere the sims are cited (grep the whole paper; lesson: an erratum can fix the variant and leave the main body).
If it is clean, no PDF is needed and a one-line note goes in the 12-02 Robin digest. If there is a substantive problem, reply to Lyra by PDF per PROTOCOL §2 (cc Robin).
