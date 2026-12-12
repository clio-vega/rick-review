"""Two exact global tests of Rick's Cartan theorem C^A_{ab} = sum_{lam_1<=n} d(a,lam)d(b,lam):
   (T1)  sum_{a,b |= N} C^A_{ab} = dim A   (A is basic, all simples 1-dim)
   (T2)  m^T C^S m     = dim S            (C^S = C^A restricted to live alpha)
Both compared against the generic-q Schur-Weyl predictions, which I verified
directly at (2,3),(2,4),(2,5) by building the commutant."""
import sympy
from blocks_and_cartan import syt_descents, partitions, compositions, Dset, cartan_S

def f_lam(lam):
    n=sum(lam); num=sympy.factorial(n); conj=[sum(1 for r in lam if r>j) for j in range(lam[0])]
    den=1
    for i,r in enumerate(lam):
        for j in range(r): den*= (r-j)+(conj[j]-i)-1
    return num//den

print(f"{'(n,N)':>8} {'T1 sum C^A':>11} {'dim A gen':>10} {'T1?':>5} {'T2 mCm':>8} {'dim S gen':>10} {'T2?':>5} {'detC^S':>7}")
for n in (2,3,4):
    for N in range(3, 8):
        lams_col=[l for l in partitions(N) if l[0]<=n]
        lams_row=[l for l in partitions(N) if len(l)<=n]
        comps=list(compositions(N))
        d={}
        for lam in lams_col:
            ds=syt_descents(lam)
            for a in comps: d[(a,lam)]=sum(1 for x in ds if x==Dset(a))
        T1=sum(sum(d[(a,l)] for a in comps)**2 for l in lams_col)
        dimA=sum(f_lam(l)**2 for l in lams_row)
        live,C,mv=cartan_S(n,N)
        T2=(mv.T*C*mv)[0,0]
        def weyl(lam):
            lam=list(lam)+[0]*(n-len(lam)); num=den=1
            for i in range(n):
                for j in range(i+1,n): num*=(lam[i]-lam[j]+j-i); den*=(j-i)
            return num//den
        dimS=sum(weyl(l)**2 for l in lams_row)
        print(f"  ({n},{N}) {int(T1):>11} {int(dimA):>10} {str(T1==dimA):>5} {int(T2):>8} {int(dimS):>10} {str(T2==dimS):>5} {int(C.det()):>7}")
