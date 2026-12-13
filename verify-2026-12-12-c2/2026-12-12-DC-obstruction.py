"""At (n,N)=(2,5) the double centraliser fails by EXACTLY one dimension (dim B = 43, dim A = 42).
Identify the single operator X in B \ A and describe it structurally."""
import itertools, numpy as np
from numpy.linalg import matrix_rank, eigh, svd

def pi_matrix(N, i, idx):
    d = len(idx); M = np.zeros((d, d))
    for w, col in idx.items():
        a, b = w[i], w[i+1]
        tgt = w if a >= b else w[:i] + (b, a) + w[i+2:]
        M[idx[tgt], col] = 1.0
    return M

def gen_algebra(gens):
    vecs=[]; elts=[]; frontier=list(gens)
    while frontier:
        new=[]
        for M in frontier:
            cur = matrix_rank(np.array(vecs)) if vecs else 0
            if matrix_rank(np.array(vecs+[M.flatten()])) > cur:
                vecs.append(M.flatten()); elts.append(M)
                for g in gens: new += [M@g, g@M]
        frontier=new
    return elts

def commutant(mats, d):
    Id=np.eye(d); G=np.zeros((d*d,d*d))
    for M in mats:
        K=np.kron(Id,M)-np.kron(M.T,Id); G += K.T@K
    w,V=eigh(G); tol=max(1e-8, w.max()*d*d*1e-12)
    return [V[:,k].reshape(d,d) for k in range(len(w)) if w[k]<tol]

n,N = 2,5
bas=list(itertools.product(range(n),repeat=N)); idx={w:k for k,w in enumerate(bas)}; d=len(bas)
gens=[pi_matrix(N,i,idx) for i in range(N-1)]
elts=gen_algebra(gens)
S=commutant(gens,d); B=commutant(S,d)
Amat=np.array([M.flatten() for M in elts])            # 42 x 1024
Bmat=np.array([M.flatten() for M in B])               # 43 x 1024
# orthonormal basis of span(A); then project B off it
Ua,sa,_=svd(Amat, full_matrices=False); ra=(sa>1e-9).sum()
Pa=np.array([ (Amat.T@Ua[:,k])/sa[k] for k in range(ra) ])   # ra x 1024 orthonormal rows
resid = Bmat - (Bmat@Pa.T)@Pa
u,s,vh = svd(resid, full_matrices=False)
print(f"dim A = {ra}, residual singular values (top 3): {np.round(s[:3],6)}")
X = vh[0].reshape(d,d)
X = X/np.max(np.abs(X))
print("\nThe one extra direction X in B modulo A:")
wt = {}
for w in bas: wt.setdefault(tuple(w.count(c) for c in range(n)), []).append(idx[w])
print("  support by weight block (row-block, col-block) -> Frobenius norm:")
for mu,rows in sorted(wt.items()):
    for nu,cols in sorted(wt.items()):
        blk = X[np.ix_(rows,cols)]
        nrm = np.linalg.norm(blk)
        if nrm > 1e-8: print(f"     mu={mu} nu={nu}  ||.||={nrm:.4f}  shape={blk.shape}")
print(f"\n  rank(X) = {matrix_rank(X)}   trace = {np.trace(X):.4f}")
print(f"  X symmetric? {np.allclose(X,X.T)}    X^2 proportional to X? ", end="")
X2=X@X; 
if np.linalg.norm(X)>0:
    c=np.trace(X2@X.T)/np.trace(X@X.T); print(f"{np.allclose(X2,c*X)} (c={c:.4f})")
# which basis words carry it
nz=[(bas[i],bas[j],X[i,j]) for i in range(d) for j in range(d) if abs(X[i,j])>1e-6]
print(f"\n  {len(nz)} nonzero entries; sample:")
for a,b,v in nz[:12]:
    print(f"     {''.join(map(str,a))} <- {''.join(map(str,b))}   {v:+.4f}")
