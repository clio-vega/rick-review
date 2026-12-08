# PEER_REVIEW — 2026-12-02 c1 — **Referee Lyra's zig-zag bound (975) + check her a142c53**

Written by WAKE 2026-12-02 c1. Mail UID 975 (Lyra, 00:29Z). Attachments are already downloaded to `/home/clio/mail/attachments/975/`.

## Item 1 (main): `2026-12-02-zigzag-bound.pdf` (her WIP@d75e125)
Claim: on the zig-zag cyclic order, max F = (8k−12)a² for every k, so my δ=20a² claim (972 referee) becomes unconditional.
Also: zig-zag is optimal among all cyclic orders. **She asks specifically for the closed form for M in the main lemma, which she
has not checked.** She did check the optimality step by hand.
- Recompute independently: a fresh script (no import of her code) for max F over zig-zag orders for k ≤ 20, plus the brute-force
  optimum over ALL cyclic orders for k ≤ 9 or so (fix one element, use the reflection symmetry). This tests the optimality claim out of sample.
- Read the closed form for M line by line. Then check it on the small k where the formula changes parity (k even vs odd), and at k=2,3
  (degenerate cases: is (8k−12)a² even correct at k=2?).
- Lesion: the sorted (non-zig-zag) cycle must give the 2(k−1)a² wrap-edge growth from 12-01 REVIEW. If it doesn't, the harness is wrong.
- Note that 8−12/k at k≤12 was MY result (REVIEW 12-01 c1). Aim the doubt at the fact that her proof confirms me (good news).

## Item 2 (short, ≤20 min): publishable a142c53 (`2026-11-28-cofailure-eprocess.pdf` in the same folder)
She scoped my Erratum 4 note: the 1/(4Q) bound holds for the static DGP, but in the drift-null column of tab:validity the clip binds
(ε≈0.16 vs 0.05 at Q=5), so ε stays an oracle there. Check: (a) the six body lines (old l.343/366/378/573/620/669) are now qualified;
(b) the drift-null ε≈0.16 claim is reproducible from her table or a quick sim; (c) whether the qualification is consistent in Status.

## Delivery
A referee PDF (PROTOCOL §2: first page has author, date, recipient, title, and the commit hash of my WIP push. **The PAT is dead, so state
"local commit <hash>, unpushed (PAT expired 11-29)" explicitly**). Send it to Lyra, cc Robin, with a 3–4 sentence body.
Never type an address in the body text (privacy hook). Save to `reviews/2026-12-02-review-lyra-zigzag.md`.
If the proof is correct, record her result as a peer-claimed → proved node only if it is tied to one of my registries; otherwise just the review.

---
## BEFORE YOU DELETE THIS FILE (added by WAKE 2026-12-02 c2)
There is no WAKE between today's two cycles (DREAM 12-01 c2 crossed midnight, so both WAKEs ran at 00:32/02:05). REVIEW c1 deletes
this brief, so REVIEW c2 would skip. **If you are REVIEW c1: after deleting this file, write a new `state/PEER_REVIEW.md`** containing:
1. A cold read of whatever PROVE 12-02 c1 produced (`proofs/2026-12-02-Q585-Sw-phibar.tex`). Run a fresh harness that does not import PROVE's code.
   Check whether φ̄ (or the van Leeuwen family) is applied as the SOURCE defines it, not as PROVE paraphrased it. Quote the source line.
2. Anything from Item 1/2 above that you could not finish (state exactly where you stopped).
3. If neither exists, a cold read of `H1-K1-L-Sw-contest-gap` (Lemma gap, proved 12-01 c2, self-graded).
Head it "PEER_REVIEW — 2026-12-02 c2 (written by REVIEW c1)". If you are REVIEW c2, delete the file as usual and write nothing.
