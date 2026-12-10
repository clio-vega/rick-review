"""Is H_N(0) Frobenius with lambda(pi_w) = [w = w_0]?
Gram matrix M_{u,v} = lambda(pi_u pi_v) = [u*v = w_0].
Claim: u*v = w_0  <=>  v >= u^{-1} w_0  (Bruhat), so M is the Bruhat zeta matrix up to
relabelling rows -> unitriangular -> det = +-1."""
import sys, itertools
from collections import defaultdict
sys.path.insert(0,'/home/clio/projects/reviews/code-2026-12-09-h1eq')
from hecke import perms, length, dem_prod, rmul_s, des_right
from fractions import Fraction

def bruhat_leq(u,v,N):
    """u <= v in Bruhat order: criterion via sorted prefixes (Ehresmann)."""
    for k in range(1,N+1):
        a=sorted(u[:k]); b=sorted(v[:k])
        if any(a[t]>b[t] for t in range(k)): return False
    return True

def run(N):
    PN=perms(N); w0=tuple(range(N,0,-1)); idx={w:k for k,w in enumerate(PN)}
    inv={w:tuple(sorted(range(1,N+1),key=lambda k:w[k-1])) for w in PN}
    # check u*v=w0 <=> v >= u^{-1} w0
    bad=0
    for u in PN:
        uiw0=tuple(inv[u][w0[k]-1] for k in range(N))  # u^{-1} w0 as a permutation (compose)
        # careful: define (u^{-1} w0)(k) = u^{-1}(w0(k))
        a=tuple(inv[u][w0[k]-1] for k in range(N))
        for v in PN:
            lhs = (dem_prod(u,v,N)==w0)
            rhs = bruhat_leq(a,v,N)
            if lhs!=rhs: bad+=1
    print(f" N={N}: 'u*v=w0 <=> v >= u^-1 w0' mismatches = {bad}")
    # Gram determinant
    M=[[1 if dem_prod(u,v,N)==w0 else 0 for v in PN] for u in PN]
    # exact determinant by fraction-free Gaussian elimination
    A=[[Fraction(x) for x in row] for row in M]; n=len(A); det=Fraction(1)
    for c in range(n):
        p=next((r for r in range(c,n) if A[r][c]!=0),None)
        if p is None: det=Fraction(0); break
        if p!=c: A[c],A[p]=A[p],A[c]; det=-det
        det*=A[c][c]
        pivinv=1/A[c][c]
        for r in range(c+1,n):
            if A[r][c]!=0:
                f=A[r][c]*pivinv
                for cc in range(c,n): A[r][cc]-=f*A[c][cc]
    print(f" N={N}: det(Gram) = {det}   NONDEGENERATE={det!=0}")

if __name__=='__main__':
    for N in eval(sys.argv[1]): run(N)
