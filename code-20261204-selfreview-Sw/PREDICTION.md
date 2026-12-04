# Prediction (2026-12-04 REVIEW c1, before running vl_fresh.py)
Fresh harness from vL math/9908099 definitions only (growth-grid switching Def 2.2.1, std by (entry, column) lrr2:53-58,
destd by weight Def 2.2.4, coplactic ops Def 3.1.1 on the Semitic word). No import of proofs/code-1203c2-Q585-Sw/check.py.
Universe: box 3 rows x 5 cols (different from check.py's 4x4), alphabet {1,2,3,4} (check.py: {1,2,3}), |inner| <= 5, |outer G| <= 3.
P1 Prop LS (inner tableau): def(c U) == def(c U') and X(cU, G) == (G', cU') for c in {e_i,f_i}, i=1..3: 0 failures.
P2 vL 3.3.1 as printed (outer tableau): 0 failures (implementation sanity).
P3 Lesion (reading order rows top->bottom, LEFT->right: not a valid order): fails non-voidly in P1.
P4 Thm main2 weight claim: for every skew SSYT T in {1,2} with wt (a',b), a'>b>=1, a'+b<=6 (box 4x6), f1 T and f2 f1 T are
   defined; cells with entry >=2 in f2f1T = (2-cells of T) u {q0}; f2 changes the eastmost 2 of T iff q0 precedes it in our
   reading order, else q0. 0 failures.
