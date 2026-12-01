# 2026-12-01 referee of Lyra 972 (3(d)) -- prediction before run
Exact max of F/k (F = sum_s p_i(s)(p_j(s)-p_j(s+1)), cyclic) under SORTED adjacent drift |p(t+1)-p(t)|<=2a, a=1:
- sorted cycle 0,1,...,k-1: max F/k = 2(k-1)  (Lyra Cor 1; predict exact match).
- zig-zag cycle 0,2,4,...,5,3,1: max F/k bounded uniformly in k, predict <= 16 for all k<=12, roughly 8-ish.
F is bilinear and translation-invariant in each judge, so the max is at increment vertices {+-2a}^(k-1): exact.
