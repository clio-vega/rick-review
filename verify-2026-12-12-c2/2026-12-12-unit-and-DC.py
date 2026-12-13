"""dim A, dim A^1, dim S (centraliser), dim B (double centraliser) for
A = im(H_N(0) -> End((k^n)^{otimes N})) at q=0, sort-descending 0-Hecke action.
Cross-check of Rick's prove314/results_25.json row (n=2,N=5): dim_A 42, dim_S 56, dim_B 43, DC 0.
Nullspaces via accumulated Gram matrix (d^2 x d^2) to stay inside the 4GB cgroup."""
import itertools, numpy as np
from numpy.linalg import matrix_rank, eigh

def pi_matrix(N, i, idx):
    d = len(idx); M = np.zeros((d, d))
    for w, col in idx.items():
        a, b = w[i], w[i+1]
        tgt = w if a >= b else w[:i] + (b, a) + w[i+2:]
        M[idx[tgt], col] = 1.0
    return M

def span_dim(mats):
    return matrix_rank(np.array([M.flatten() for M in mats])) if mats else 0

def gen_algebra(gens):
    vecs = []; elts = []; frontier = list(gens)
    while frontier:
        new = []
        for M in frontier:
            cur = matrix_rank(np.array(vecs)) if vecs else 0
            if matrix_rank(np.array(vecs + [M.flatten()])) > cur:
                vecs.append(M.flatten()); elts.append(M)
                for g in gens: new += [M @ g, g @ M]
        frontier = new
    return elts

def commutant(mats, d):
    """basis of {X : XM = MX for all M in mats}, via Gram accumulation."""
    Id = np.eye(d); G = np.zeros((d*d, d*d))
    for M in mats:
        K = np.kron(Id, M) - np.kron(M.T, Id)
        G += K.T @ K
    w, V = eigh(G)
    tol = max(1e-8, w.max() * d * d * 1e-12) if w.max() > 0 else 1e-8
    return [V[:, k].reshape(d, d) for k in range(len(w)) if w[k] < tol]

for (n, N) in [(2,3), (2,4), (2,5)]:
    bas = list(itertools.product(range(n), repeat=N))
    idx = {w: k for k, w in enumerate(bas)}; d = len(bas)
    gens = [pi_matrix(N, i, idx) for i in range(N-1)]
    elts = gen_algebra(gens); I = np.eye(d)
    dimA, dimA1 = span_dim(elts), span_dim(elts + [I])
    S = commutant(gens, d); dimS = len(S)
    B = commutant(S, d); dimB = len(B)
    both = span_dim(elts + [I] + list(B))
    print(f"n={n} N={N}: dimV={d:3d}  dimA={dimA:3d}  dimA^1={dimA1:3d} "
          f"(unit already in A? {dimA1==dimA})  dimS={dimS:3d}  dimB={dimB:3d}  "
          f"A^1==B? {both==dimB==dimA1}  [A^1+B spans {both}]")
