"""The reconciliation lemma: every max increasing run of T in SYT(lambda) has length <= lambda_1.
Hence for lambda_1 <= n the restriction 'max alpha <= n' is VACUOUS, and
  sum_{alpha: max alpha <= n} d(alpha,lambda) = f^lambda = f^{lambda'}."""
from conj_test import partitions, syt, descents
def runs(T, N):
    D = sorted(descents(T)); cuts=[0]+D+[N]
    return [cuts[i+1]-cuts[i] for i in range(len(cuts)-1)]
bad=0; tot=0
for N in range(1,9):
    for lam in partitions(N):
        for T in syt(lam):
            tot+=1
            if max(runs(T,N)) > lam[0]: bad+=1
print(f"max run <= lambda_1 for all SYT, N<=8: violations {bad}/{tot}")
# and the resulting identity
print("\nsum_{alpha: max<=n} d(alpha,lam) == f^lam == f^{lam'} for lam_1<=n:")
bad2=0;tot2=0
for N in range(1,8):
    for n in range(1,N+1):
        for lam in partitions(N):
            if lam[0]>n: continue
            s=sum(1 for T in syt(lam) if max(runs(T,N))<=n)
            lt=tuple(sorted((sum(1 for x in lam if x>i) for i in range(lam[0])),reverse=True))
            tot2+=1
            if not (s==len(syt(lam))==len(syt(lt))): bad2+=1
print(f"  violations {bad2}/{tot2}")
