from clio_prove302 import *
# (A1) claims l(u) = sum over block pairs AxB,AxC,AxD,AxE,BxD,BxE,CxD,CxE,DxE.
# Test that literal enumeration against l(u).
def blocks(n,m):
    N=n+m
    return {'A':tuple(range(n-1,n-m,-1)),'B':(n,),'C':tuple(range(N-1,n,-1)),
            'D':tuple(range(n-m,0,-1)),'E':(0,)}
ORDER=['A','B','C','D','E']
LISTED=[('A','B'),('A','C'),('A','D'),('A','E'),('B','D'),('B','E'),('C','D'),('C','E'),('D','E')]
def cross(X,Y): return sum(1 for x in X for y in Y if x>y)   # X before Y positionally
print(f"{'(n,m)':>8} {'l(u)':>5} {'listed9':>8} {'internals':>9} {'BxC':>4} {'listed+int':>10}")
for n in range(2,8):
    for m in range(2,n+1):
        B=blocks(n,m)
        listed=sum(cross(B[x],B[y]) for x,y in LISTED)
        internals=sum(inversions(B[k]) for k in ORDER)
        bxc=cross(B['B'],B['C'])
        lu=inversions(u_oneline(n,m))
        flag = "" if listed==lu else ("  listed9 != l(u)")
        print(f"{str((n,m)):>8} {lu:>5} {listed:>8} {internals:>9} {bxc:>4} {listed+internals:>10}{flag}")
# also: which listed pairs are identically zero?
print()
print("zero-contribution pairs among the 9 listed (n=5,m=3):")
B=blocks(5,3)
for x,y in LISTED:
    c=cross(B[x],B[y])
    if c==0: print(f"   {x}x{y} = 0")
print("internal (within-block) inversions, n=5,m=3:", {k:inversions(B[k]) for k in ORDER})
