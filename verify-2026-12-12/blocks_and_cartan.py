"""Part 2: (a) is the big simple really an isolated M_m block of S?
(b) independent combinatorial C^A = C^S check via SYT descent sets,
(c) det C^S for a range of (n,N), (d) sum rules m^T C m = dim S."""
import numpy as np, itertools, sympy, json
from verify_prove315 import pi_matrices, commutant, nullspace, rref, rank, span_basis

P = 2147483647

def center_blocks(n, N, p=P):
    mats, W = pi_matrices(n, N); d = len(W)
    gens = [(M - np.eye(d, dtype=np.int64)) % p for M in mats]
    Sb = commutant(gens, d, p); k = Sb.shape[0]
    rows = []
    for j in range(k):
        Mj = np.zeros((k, d*d), dtype=np.int64)
        for i in range(k):
            Mj[i] = (Sb[i] @ Sb[j] - Sb[j] @ Sb[i]).reshape(-1) % p
        rows.append(Mj.T)
    Z = nullspace(np.vstack(rows) % p, p)          # coords in Sb basis
    Zm = np.tensordot(Z, Sb, axes=(1,0)) % p        # (z, d, d) actual matrices
    z = Zm.shape[0]
    # find primitive idempotents of the commutative algebra Z: factor minpoly of generic elt
    flatZ = Zm.reshape(z, -1) % p
    A_sol = flatZ.T % p
    def coords(v):
        R2, piv2 = rref(np.hstack([A_sol, (v % p)[:, None]]), p)
        c = np.zeros(z, dtype=np.int64)
        for i, pc in enumerate(piv2):
            if pc < z: c[pc] = R2[i, -1]
        return c % p
    rng = np.random.default_rng(7)
    for _ in range(50):
        co = rng.integers(1, p, size=z)
        g = np.tensordot(co, Zm, axes=(0,0)) % p
        # minpoly of g inside Z (commutative): Krylov on the coordinate rep
        Lg = np.array([coords((g @ Zm[i]).reshape(-1)) for i in range(z)], dtype=np.int64).T % p
        x = sympy.symbols('x')
        cp = sympy.Matrix(Lg.tolist()).charpoly(x)
        poly = sympy.Poly(cp.as_expr(), x, modulus=p)
        facs = poly.factor_list()[1]
        if all(f.degree() == 1 for f, e in facs):
            idems = []
            for f, e in facs:
                a0, a1 = f.all_coeffs()
                root = (-int(a1) * pow(int(a0), p-2, p)) % p
                # idempotent = product over other factors of (g - r')/(r - r'), raised to kill nilpotents
                e_mat = np.eye(d, dtype=np.int64)
                for f2, e2 in facs:
                    if f2 == f: continue
                    b0, b1 = f2.all_coeffs()
                    r2 = (-int(b1) * pow(int(b0), p-2, p)) % p
                    inv = pow((root - r2) % p, p-2, p)
                    e_mat = (e_mat @ ((g - r2*np.eye(d, dtype=np.int64)) % p) * inv) % p
                for _ in range(8):   # Newton lift to idempotent
                    e_mat = (3*(e_mat@e_mat) - 2*(e_mat@e_mat@e_mat)) % p
                idems.append(e_mat)
            # block dims and whether each block is semisimple
            res = []
            for em in idems:
                zS = span_basis([ (em @ Sb[i]).reshape(-1) % p for i in range(k) ], p)
                bd = zS.shape[0]
                # radical of this block via trace form
                Bm = zS.reshape(-1, d, d)
                m = Bm.shape[0]
                G = np.zeros((m, m), dtype=np.int64)
                for i in range(m):
                    G[i] = (Bm[i].reshape(1,-1) @ Bm.transpose(0,2,1).reshape(m,-1).T) % p
                res.append((bd, bd - rank(G, p)))
            return z, sorted(res)
    return z, None

# ---- combinatorial Cartan: C^A_{ab} = sum_{lambda_1 <= n} d(a,lambda) d(b,lambda) ----
def syt_descents(lam):
    """all SYT of shape lam, return list of descent sets"""
    n = sum(lam)
    out = []
    def rec(T, k):
        if k > n: out.append([r[:] for r in T]); return
        for i in range(len(lam)):
            if len(T[i]) < lam[i] and (i == 0 or len(T[i-1]) > len(T[i])):
                T[i].append(k); rec(T, k+1); T[i].pop()
    rec([[] for _ in lam], 1)
    res = []
    for T in out:
        pos = {}
        for i, row in enumerate(T):
            for j, v in enumerate(row): pos[v] = i
        res.append(frozenset(i for i in range(1, n) if pos[i+1] > pos[i]))
    return res

def partitions(n, maxpart=None):
    if maxpart is None: maxpart = n
    if n == 0: yield (); return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n-k, k): yield (k,) + rest

def compositions(n):
    for mask in range(1 << (n-1)):
        cuts = [i+1 for i in range(n-1) if mask >> i & 1]
        parts, prev = [], 0
        for c in cuts + [n]: parts.append(c-prev); prev = c
        yield tuple(parts)

def Dset(alpha):
    s, out = 0, []
    for a in alpha[:-1]: s += a; out.append(s)
    return frozenset(out)

def cartan_S(n, N):
    live = [a for a in compositions(N) if len(a) >= N - n + 1]
    lams = [l for l in partitions(N) if l[0] <= n]
    dmat = {}
    for lam in lams:
        ds = syt_descents(lam)
        for a in live:
            dmat[(a, lam)] = sum(1 for x in ds if x == Dset(a))
    C = sympy.Matrix(len(live), len(live),
        lambda i, j: sum(dmat[(live[i], l)]*dmat[(live[j], l)] for l in lams))
    m = [sympy.binomial(n + len(a) - 1, N) for a in live]
    mv = sympy.Matrix(m)
    return live, C, mv

print("=== (a) block structure of S: (dim Z(S), [(block dim, block rad dim)]) ===")
for (n, N) in [(2,3), (2,4), (2,5)]:
    print(f"  (n,N)=({n},{N}): ", center_blocks(n, N), flush=True)

print("\n=== (b),(c),(d) combinatorial C^S, det, and m^T C m vs dim S ===")
for (n, N) in [(2,3),(2,4),(2,5),(2,6),(2,7),(3,4),(3,5),(3,6),(4,5)]:
    live, C, mv = cartan_S(n, N)
    tot = (mv.T * C * mv)[0, 0]
    # generic q-Schur dim = sum over lam with <= n rows of (Weyl dim)^2
    def weyl(lam):
        lam = list(lam) + [0]*(n - len(lam))
        num = 1
        for i in range(n):
            for j in range(i+1, n):
                num *= (lam[i]-lam[j] + j - i)
        den = 1
        for i in range(n):
            for j in range(i+1, n): den *= (j - i)
        return num // den
    gen = sum(weyl(l)**2 for l in partitions(N) if len(l) <= n)
    print(f"  (n,N)=({n},{N}): #simples={len(live)}  det C^S={C.det()}  "
          f"m^T C m={tot}  generic dim S_q={gen}  match={tot==gen}", flush=True)

print("\n=== duplicate rows of C^S: which index pairs? ===")
for (n, N) in [(2,4),(2,5),(3,5)]:
    live, C, mv = cartan_S(n, N)
    dups = [(live[i], live[j]) for i in range(len(live)) for j in range(i+1, len(live))
            if list(C.row(i)) == list(C.row(j))]
    print(f"  ({n},{N}): identical-row pairs = {dups}")
    print(f"         reversal pairs       = {[(a, a[::-1]) for a in live if a != a[::-1] and a[::-1] in live][:6]}")
