# REVIEW 2026-12-01 c1 — fresh harness for Thm red (written BEFORE running)
Engine layer reused (Board.journey, readout, mosaic_of, census); harness, bracket code, hw/revrot, and the
construction of orders and of the prefix mosaic M' are written fresh here.
Predictions, census sizes <= 6, two-row alpha:
- P1 (C_j) for all j: 1025/1025 (as PROVE reports).
- P2 For each j>=1: M' (after Y_{j-1}) has nest-A cells exactly (a-j+1,b), nest B is an order ideal: 100%.
- P3 T' := readout(M',0,+1,'N') (independent code path: unique_flock + migrate_flock) equals Z restricted to S\H,
     in the SAME box frame as the full-run landings: 100% (708). If frames differed, this would fail broadly.
- P4 T' is an LR (lattice-word) tableau of content (a-j+1,b): 100%.
- P5 (L) on M' directly: R'=sh(y.X) = sh(X) + {rightmost unmatched 1 of T'}: 100%.
- P6 K1 end: kappa(P) == hw(revrot(T)) with my own bracket/hw: 100% of two-row mosaics.
- Lesion: replace "rightmost unmatched 1" by "leftmost unmatched 1" in (C_j), rows 0<j<#unmatched (where the two differ):
  rows where #unmatched>=2 (predict >50% of those rows fail).

## RESULTS (size <= 6, out6.txt) -- appended after the run
317 two-row mosaics. P1 (C_j) 1025/1025. P2 708/708 (nest A) and 708/708 (B, C ideals). P3 T'==Z|S\H 708/708.
P4 708/708. P5 (L) on M' 708/708; p == j-th rightmost unmatched 1 of T 708/708. Z==f^{j-1}T 708/708.
P6 K1 317/317. Also T == readout(+,N) 317/317. Lesion (leftmost unmatched): holds 0/395 informative rows (teeth).
All predictions met. (The first line of out6.txt is an import side effect of an engine module, not this harness.)
