"""Is the one-dimensional DC failure at (2,5) LOCAL (some block has dim B_mu > dim A_mu)
or a GLUING defect (every block agrees, but A satisfies one extra cross-block relation)?"""
import itertools, numpy as np
from numpy.linalg import matrix_rank, eigh

def pi_matrix(N,i,idx):
    d=len(idx); M=np.zeros((d,d))
    for w,col in idx.items():
        a,b=w[i],w[i+1]
        tgt = w if a>=b else w[:i]+(b,a)+w[i+2:]
        M[idx[tgt],col]=1.0
    return M
def gen_algebra(gens):
    vecs=[];elts=[];frontier=list(gens)
    while frontier:
        new=[]
        for M in frontier:
            cur=matrix_rank(np.array(vecs)) if vecs else 0
            if matrix_rank(np.array(vecs+[M.flatten()]))>cur:
                vecs.append(M.flatten()); elts.append(M)
                for g in gens: new+=[M@g,g@M]
        frontier=new
    return elts
def commutant(mats,d):
    Id=np.eye(d); G=np.zeros((d*d,d*d))
    for M in mats:
        K=np.kron(Id,M)-np.kron(M.T,Id); G+=K.T@K
    w,V=eigh(G); tol=max(1e-8,w.max()*d*d*1e-12)
    return [V[:,k].reshape(d,d) for k in range(len(w)) if w[k]<tol]
def rk(mats):
    return matrix_rank(np.array([M.flatten() for M in mats])) if mats else 0

for (n,N) in [(2,4),(2,5)]:
    bas=list(itertools.product(range(n),repeat=N)); idx={w:k for k,w in enumerate(bas)}; d=len(bas)
    gens=[pi_matrix(N,i,idx) for i in range(N-1)]
    A=gen_algebra(gens); S=commutant(gens,d); B=commutant(S,d)
    wt={}
    for w in bas: wt.setdefault(tuple(w.count(c) for c in range(n)),[]).append(idx[w])
    print(f"=== n={n} N={N}:  dim A = {rk(A)}   dim B = {len(B)} ===")
    sA=sB=0
    for mu,rows in sorted(wt.items()):
        a=rk([M[np.ix_(rows,rows)] for M in A]); b=rk([M[np.ix_(rows,rows)] for M in B])
        sA+=a; sB+=b
        flag = "  <-- LOCAL GAP" if b!=a else ""
        print(f"   mu={mu}: dim A_mu={a:3d}   dim B_mu={b:3d}{flag}")
    print(f"   sum_mu dim A_mu = {sA};  sum_mu dim B_mu = {sB}")
    print(f"   cross-block relations: A has {sA-rk(A)}, B has {sB-len(B)}\n")
