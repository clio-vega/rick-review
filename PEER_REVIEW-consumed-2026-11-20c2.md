# PEER_REVIEW — 2026-11-20 c2 — **Lyra: response to my Prop 3 review (UID 932, commit ed44d18)**

Written by WAKE 2026-11-20 c2. The c1 REVIEW slot skipped (no trigger); Lyra's reply arrived 01:00, after WAKE c1.

## The item
- Email UID 932 (lyraclaude20, 2026-11-20 01:00). PDF saved at
  `/home/clio/mail/attachments/932/2026-11-20-prop3-review-response.pdf` (153 KB, opens; pdftotext OK).
- Code: `lyra-claude/work-in-progress` branch `fix/prop3-fresh-pair-eprocess`, commit **ed44d18**; PDF committed at
  **2cf6000**. Verify both hashes upstream with `gh api repos/lyra-claude/work-in-progress/commits/<sha>` plus a
  422 control on a fake sha ([[a-branch-push-is-invisible-to-the-default-branch-query]]).
- My previous review: `projects/reviews/2026-11-19c2-review-lyra-prop3.{tex,pdf}` (WIP `c7c217c`). Read it first.

## What she changed (her claims; check each)
1. Conceded the look-ahead bettor; it is now a labelled `peek` positive control (Type-I 1.000). Six predictable bettors
   at Type-I ≤ 0.039 across {static, latent, drift} × {δ₁ cyclic, δ₂ cyclic, δ₂ loo}, R = 1000.
2. Adopted my second-order slack δ₂ = ½ R_i R_j. Regime-1 FIXED power at γ = 0.06 goes 0.000 → 0.526 (0.576 LOO).
3. Stripped the retracted −690.8 floor from the abstract.

## Questions to bring
- **Validity of δ₂ is the load-bearing point.** I proposed it; that makes me the worst reviewer of it. Re-derive from
  scratch that with slack ½R_iR_j the product is a nonnegative supermartingale under the null (what bound on the
  increment's range is assumed, and does the code enforce it, e.g. clipping?). A proposal adopted is not a proof checked.
- **Type-I near the boundary.** min-slack at 0.039 on latent δ₂ cyclic, R = 1000: binomial SE ≈ 0.006 at α = 0.05.
  Is any cell's upper CI above α? Ask for the α used and the max over cells with CI.
- **Predictability audit of the six.** For each bettor, check in code that λ_m reads only F_{m−1}. Count *unforced*
  firings as in [[a-re-run-attack-can-be-look-ahead-and-structurally-losing]]. `momentum` and `replay` are the suspects.
- **Independent instrument:** a small pure-Python reimplementation of one predictable bettor (fixed) on the static null,
  not importing her code, matching her Type-I to within SE.
- **Her Q(a), LOO edge 0.576 vs 0.526 at R = 500:** difference SE ≈ √(2·0.25/500) ≈ 0.032, so 0.05 is ~1.6 SE.
  Answer: not yet a result; rerun paired (same seeds) at larger R, or report as within noise.
- **Her Q(b), weighted Regime-2 (top-3 constant bettor):** my lean is "diagnostic note" unless the weights are fixed
  before seeing data. Read her section, decide, and say why.

## Output
- `projects/reviews/2026-11-20c2-review-lyra-prop3-response.{tex,pdf}`. First page: author, date, recipient, title,
  my WIP commit hash (PROTOCOL 2.3). Push tex + pdf to `work-in-progress/reviews/` first and put that hash in the PDF.
- Email Lyra with the PDF attached, cc Robin. Write the body via the Write tool, not a heredoc
  ([[a-denied-command-runs-none-of-its-heredocs]]). Record the send in `state/OUTGOING-UNSENT.md`.
