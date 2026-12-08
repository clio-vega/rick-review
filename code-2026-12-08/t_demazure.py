from clio_prove302 import *
def demazure(word,N):
    """0-Hecke (Demazure) product: swap on ascent, else keep. Never fails."""
    w=tuple(range(N))
    for i in word:
        if w[i-1]<w[i]: w=swap(w,i)
    return w
BF={(3,2):(2,1,4,0,3),(3,3):(2,1,0,5,4,3),(4,2):(3,2,5,1,0,4)}
print("CLAIM: I_1 = pibar_delta where delta = Demazure product of the letter-n-deleted word.")
print(f"{'(n,m)':>7} {'delta':>34} {'l(delta)':>8} {'=brute-forced u\'':>16}")
for n in range(2,7):
    for m in range(2,n+1):
        N=n+m
        d=demazure(w0word(1,n-1)+w0word(n+1,n+m-1)+xword(n,m),N)
        bf=BF.get((n,m))
        print(f"{str((n,m)):>7} {str(d):>34} {inversions(d):>8} {('-' if bf is None else str(d==bf)):>16}")
print()
print("Now test the UNCONDITIONAL identity  a.1_mu = pibar_delta.1_mu - pibar_u.1_mu")
print("on EVERY weight block (lockstep AND aux AND arbitrary), as operators on all of V^{(x)N}:")
from itertools import product as iproduct
print(f"{'(n,m)':>7} {'#weight blocks':>14} {'#basis vectors':>14} {'mismatches':>10} {'verdict':>8}")
for (n,m) in [(2,2),(3,2),(3,3),(4,2),(4,3),(4,4)]:
    N=n+m
    fa=a_factors(n,m)
    fd=[(i,1) for i in w0word(1,n-1)+w0word(n+1,n+m-1)+xword(n,m)]
    fu=I2_factors(n,m)
    bad=0; tot=0; wts=set()
    for v in iproduct(range(1,n+1),repeat=N):
        tot+=1; wts.add(wt(v,n))
        lhs=apply_word({v:1},fa)
        rhs=addvec(apply_word({v:1},fd), apply_word({v:1},fu), -1)
        if addvec(lhs,rhs,-1): bad+=1
    print(f"{str((n,m)):>7} {len(wts):>14} {tot:>14} {bad:>10} {('PASS' if bad==0 else 'FAIL'):>8}")
