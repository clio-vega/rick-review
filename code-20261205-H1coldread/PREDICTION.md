# Cold-read predictions, REVIEW 2026-12-05 c2 (written before any run)
Fresh Sigma (sig.py): English coords (row, col), inward jdt, hole takes the smaller of right/below, below on a tie;
process mu's cells bottom English row first, right to left; label = row+1. Own translation normal form.
P1 H1: Phi_G(P) == Sigma_mine(kappa P) up to translation: 100% at size<=6 (p=0.97).
P2 Lemma gk EXACT (no normalisation): g(rho^{-1}P) == kappa(P) as dicts: 100% at <=5 and <=6 (p=0.75; the tex only
   checked exactness at <=4 -- risk that frame origin differs by a translation at larger size).
P3 lesion rho (rotate(P,2)) g == kappa: fails on a majority (p=0.85). Tabulate first: on how many is it even defined?
P4 lesion identity g(P) == kappa(P): fails on a majority (p=0.85).
P5 control: Sigma_mine agrees with rot.sigma_fresh 100% (two independent codings of one definition).
P6 size-7 sample (max(|lam|,|mu|)=7, first ~300 elements): P1 holds 100% (p=0.9).
