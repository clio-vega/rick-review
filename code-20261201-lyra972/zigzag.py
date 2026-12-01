import itertools
from fractions import Fraction
def profiles(k):
    for inc in itertools.product((-2,2),repeat=k-1):
        p=[0]
        for d in inc: p.append(p[-1]+d)
        yield p
def F(pi,pj,order):
    k=len(order); return sum(pi[order[s]]*(pj[order[s]]-pj[order[(s+1)%k]]) for s in range(k))
for k in range(2,13):
    srt=list(range(k)); zz=list(range(0,k,2))+list(range(k-1 if (k-1)%2 else k-2,0,-2))
    assert sorted(zz)==srt
    P=list(profiles(k))
    mS=max(F(a,b,srt) for a in P for b in P); mZ=max(F(a,b,zz) for a in P for b in P)
    print(k, 'sorted max F/k =',Fraction(mS,k),' (2(k-1)=',2*(k-1),')  zigzag max F/k =',Fraction(mZ,k), float(Fraction(mZ,k)))
