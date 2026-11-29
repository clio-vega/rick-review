"""Exact binomial tails and Clopper-Pearson intervals (mpmath/sympy-free: bisection on exact tails)."""
from math import comb
from math import lgamma, log, exp
def lpmf(j, n, p): return lgamma(n+1)-lgamma(j+1)-lgamma(n-j+1)+(j*log(p) if j else 0)+((n-j)*log(1-p) if n-j else 0)
def tail_ge(k, n, p): return sum(exp(lpmf(j, n, p)) for j in range(k, n+1))
def cp(k, n, a=.05):
    def solve(f, lo=0., hi=1.):
        for _ in range(80):
            mid = (lo+hi)/2; (lo, hi) = (mid, hi) if f(mid) else (lo, mid)
        return lo
    lo = 0. if k == 0 else solve(lambda p: tail_ge(k, n, p) < a/2)
    hi = 1. if k == n else solve(lambda p: 1-tail_ge(k+1, n, p) > a/2)
    return lo, hi
for lab, k, n in [('main block-end', 43+53+58+50, 8000), ('main every-pair', 54+60+65+60, 8000),
                  ('loose block-end', 54+49+56+61, 8000), ('loose every-pair', 61+67+70+72, 8000),
                  ('power main blk g=.05', 387, 500), ('power loose blk g=.05', 355, 500),
                  ('Lyra main blk null', 16, 500), ('Lyra loose blk null', 22, 500)]:
    lo, hi = cp(k, n); print(f"{lab:24s} {k}/{n} = {k/n:.4f}  CP95 [{lo:.4f},{hi:.4f}]")
print("P(Bin(500,.0275)>=22) =", round(tail_ge(22, 500, .0275), 4))
print("P(Bin(500,.0255)>=16) =", round(tail_ge(16, 500, .0255), 4))
print("P(Bin(500,.05)>=22)   =", round(tail_ge(22, 500, .05), 4))
print("P(Bin(500,.0338)>=27) =", round(tail_ge(27, 500, .0338), 4))
print("power: P(Bin(500,.774)>=408) =", round(tail_ge(408, 500, .774), 4), "(Lyra main 0.816 = 408/500)")
print("power: P(Bin(500,.710)>=378) =", round(tail_ge(378, 500, .710), 4), "(Lyra loose 0.756 = 378/500)")
