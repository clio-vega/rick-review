# PREDICTION (written before running zz_check.py), REVIEW 2026-12-02 c1
Paper check of Lyra 975 (zig-zag bound) done first, by hand:
- Lemma 1 (M_tu = 1[a_u <= t < d_u] for unimodal cycles): I expect it to hold exactly.
- Theorem 1 case table (d_u - a_u = 1 / 3 / 2): expect sum 2k-3 for all k in 2..20, both parities.
- Theorem 2 (min over all cyclic orders of max F/(4a^2) = 2k-3): expect it to hold k=2..10.
- My own addition (not in her PDF): the minimiser is UNIQUE up to rotation + reversal (= zig-zag),
  because equality in Thm 2 forces sum d = 2(k-1) (unimodal) and d_e in {1,2}.
- Lesion: sorted cycle must give k(k-1)/2 (units 4a^2), i.e. F/k = 2(k-1)a^2.
- Lesion 2: a shifted Lemma-1 formula 1[a_u < t < d_u] must FAIL the M check.
