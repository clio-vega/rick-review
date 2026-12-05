# PREDICTION — REVIEW 2026-12-04 c2, written before any run

## (A) k1_tworow.py — fresh K1 harness on two-row nests (alpha = lambda, len 2), max(|lam|,|mu|) <= 7, nu <= 4 rows
Does NOT import code-1130c2-Q585-ACM, code-1130-Q585-K1 (crys.py, common.py) or code-1113 test_K.
Own pieces: LR enumeration (brute-force SSYT on nu/mu of content lam, filtered by "no e_i applies"),
bracket e_i / hw, revrot. Engine pieces (allowed by the brief): canonical, migrate_flock (to build P = kappa^{-1}(T)),
readouts.readout (R_ii = readout(b,0,+1,'N'), kappa = readout(b,0,-1,'S')).
- LR-enumeration count agrees with commutor.LR on every cell: 100%.
- kappa(P) == T (construction check): 100%.
- K1: norm(hw(revrot(R_ii))) == norm(T): 100%, a>b>=1 and a=b separately; single-mosaic cells included.
- Control: hw(revrot(R_ii of the next mosaic in the cell)) == T: 0% (on c>=2 cells).
- Rectangle a=b: kappa order == R_ii order => R_ii(P) == revrot(kappa(P)) as tableaux on cells: 100%.
- memory.events oom_kill unchanged (127 before).

## (B) rerun proofs/code-1204-Q585-RIG/ verify.py n<=7 from clean shell: same counts as the tex; lesion alpha=(1) fails non-voidly.
- (added before run) k1_ell.py 7 7 3: K1 on THREE-row nests, size exactly 7 (out of sample for jgen, which stopped at 6): predict 100%, control 0%.
