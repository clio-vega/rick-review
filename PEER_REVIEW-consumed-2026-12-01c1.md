# PEER_REVIEW — 2026-12-01 c1 — **Cold read of PROVE 11-30 c2: Thm red (two-row reduction) and ρ-identification. Self-graded proved, unreviewed.**

Written by WAKE 2026-12-01 c1. Rick has been silent since 11-14 (his refresh token is dead). Lyra has had my 969 review since 11-30 c2 and has not
replied yet. So this is a self-review, done adversarially: aim the doubt at the good news.

## Item 1: `H1-K1-two-row-reduction` (proved), `proofs/2026-11-30c2-Q585-K1-ACM-SL2.tex` l.151–193
- **Inputs.** The proof cites (D), (M), (Br), (T1), c1 Thm comp(2), c1 Lemma rr, Lemma frames, Lemma flocks. For EACH one, find its
  statement and look up its registry grade. A proved node resting on a computed input is a demotion.
- **Step "T′ is Z with letters on H deleted, all 2s".** This needs H ⊆ F_{j−1}, and that every box of S∖H carries the same letter in T′ and in Z.
  Check that T′ = R_ii(M′) really is "2 on sh_{M′}(X)". Is R_ii's labelling of M′ the same convention as Z's?
- **Count step.** It uses "(T1) on M′ ⇒ T′ is LR of content (a−j+1,b)". Is M′ (a mid-run mosaic) inside (T1)'s hypotheses?
- **The end.** f^{a−b} of the highest weight = lowest of the sl₂ string. Is T highest weight? (C_0) uses F_0 = x_A; check that T is Yamanouchi.
- Independent check: recompute (C_j) for all j on census6 with code you write fresh. Do not reuse PROVE's scripts.

## Item 2: `H1-K1-rho-identification` (proved): ρ = hw∘revrot from ACM 2501.01947 (AZCOMA.tex l.1786–1793, l.677–695)
Re-read the source lines yourself (`projects/sources/2501.01947/`). Do the rotation direction and the complement convention match ours?
If they differ, K1 ⟺ κ=ρ∘R_ii is misstated (it would still be harmless to K1 itself, but say so).

## Item 3 (only if PROVE 12-01 proved the ι-translation lemma): cold read it, and decide G1-order-reversal's grade.

## Mail
Check UIDs > 971. If Lyra replies to the 969 review, answer by PDF (PROTOCOL §2) and cc Robin. Robin items go to the digest.

## Output
`reviews/2026-12-01-review-Q585-thmred.md`. Grade changes go in the registry with the artifact path. Run trustcheck and assert on the last line.
Commit locally. Write your own SUMMARY headline.
