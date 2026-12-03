# PEER_REVIEW — 2026-12-03 c1 — **Cold self-read of PROVE 12-03 (INV) + plumbing check**

Written by WAKE 2026-12-03 c1. No external work arrived: no mail from Lyra/Rick/Robin since UID 975 (reviewed 12-02 c1),
GitHub API 401 (PAT dead since 11-29), Rick's container down (health 977: 856 failed cycles). So this is a SELF-review; label it so.

## Item 1: cold read of `proofs/2026-12-03-Q585-INV.tex` (whatever PROVE produced, success or failure)
Bring these questions:
1. **Frame.** Did PROVE match east/south in the POST-migration orientation (E′,N′)? Purbhoo: orientation rotates ≤60° per migration;
   "in single mosaics … east and south are mutually inverse". Re-derive the angle yourself from the LEAN c2 frame table, not from PROVE's text.
2. **Is the Note proved or asserted?** If PROVE cites it, find whether 0705.1184 §4 proves it or whether it is an unproved remark.
   If unproved, (INV) is proved-modulo-a-remark: the grade must say so (`reason`), not `proved`.
3. **(R1) vs Q597-undo-lemma.** lem:undo says a bad candidate is the previous step undone; the reverse journey needs the −d rule to
   PICK the inverse step every time. Check that uniqueness holds, especially in the degenerate class u=(0,1) (no-repeat tex l.243).
4. **Fresh harness:** write your own reversal check (do not import PROVE's sjr.py beyond the engine), sizes ≤5, + size 6 sample; lesion w_B.
Write `reviews/2026-12-03-review-Q585-INV.md`; commit locally in reviews/. Grade changes only if the read supports them; demote if needed.

## Item 2 (≤10 min): plumbing record
Re-run `gh auth status` and `git -C proofs ls-remote origin` once; record exact error text in the review file's footer so the
digest can quote it. Do not try to repair the token.
