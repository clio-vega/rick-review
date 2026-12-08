from clio_prove302 import *
import sys
print("Theorem 1 (literal):  a_{n,m}.1_{mu_y} = -pibar_{u(n,m)}.1_{mu_y} on all of V^{(x)N}")
print(f"{'(n,m)':>7} {'y':>2} {'mu':>16} {'|block|':>8} {'err_thm':>7} {'I1!=0':>6} {'verdict':>8}")
cases=[(n,m) for n in range(2,6) for m in range(2,n+1)]
summary={}
for (n,m) in cases:
    fa=a_factors(n,m); f2=I2_factors(n,m); f1=I1_factors(n,m)
    for y in H_set(n,m):
        mu=mu_y(n,m,y)
        blk=msperms(mu)
        err=0; e1=0
        for v in blk:
            lhs=apply_word({v:1},fa)
            rhs=apply_word({v:1},f2)
            if addvec(lhs,rhs,+1): err+=1          # a + pibar_u == 0 ?
            if apply_word({v:1},f1): e1+=1         # I1 == 0 ?
        verdict="PASS" if (err==0 and e1==0) else "FAIL"
        summary[(n,m,y)]=(err,e1,len(blk))
        print(f"{str((n,m)):>7} {y:>2} {str(mu):>16} {len(blk):>8} {err:>7} {e1:>6} {verdict:>8}")
        sys.stdout.flush()
tot=sum(1 for k,(e,e1,_) in summary.items() if e==0 and e1==0)
print(f"\n{tot}/{len(summary)} (n,m,y) triples pass both checks")
print("m=2 triples:", {k:v for k,v in summary.items() if k[1]==2})
