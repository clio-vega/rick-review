"""Independent computation of dim A = dim image(H_N(0) -> End(V^{otimes N})) at q=0,
cross-checked against (a) Rick's dim_A in cartan_results.json, (b) Clio's Remark 8
dim A = sum_{ell(lambda)<=n} (f^lambda)^2, and (c) his Cartan row/col sums.
0-Hecke action (sorting operators): pi_i(w) = w if w_i <= w_{i+1}, else w.s_i."""
import itertools, json
from conj_test import partitions, syt

P = 2147483647   # 2^31-1, same prime Rick used

def dim_A(n, N):
    words = list(itertools.product(range(1, n+1), repeat=N))
    widx = {w: i for i, w in enumerate(words)}
    dV = len(words)
    # pi_i as a permutation-with-fixpoints map on words
    def pi(i, w):
        if w[i-1] <= w[i]: return w
        return w[:i-1] + (w[i], w[i-1]) + w[i+1:]
    # build rho(pi_w) for all w in S_N by Demazure/reduced-word composition
    def length(p): return sum(1 for a in range(N) for b in range(a+1,N) if p[a]>p[b])
    ident = tuple(range(1, N+1))
    # BFS over S_N recording one reduced word each
    red = {ident: []}
    frontier = [ident]
    while frontier:
        nxt = []
        for p in frontier:
            for i in range(1, N):
                q = list(p); q[i-1], q[i] = q[i], q[i-1]; q = tuple(q)
                if length(q) > length(p) and q not in red:
                    red[q] = red[p] + [i]; nxt.append(q)
        frontier = nxt
    assert len(red) == __import__('math').factorial(N)
    rows = []
    for p, word in red.items():
        # rho(pi_p) = pi_{i1} ... pi_{ik} acting on each word; track image of each basis word
        img = list(words)
        for i in word:
            img = [pi(i, w) for w in img]
        # matrix as a sparse 0/1: column widx[img[j]] gets 1 in row j -> flatten
        row = [0]*(dV*dV)
        for j, w in enumerate(img):
            row[j*dV + widx[w]] = 1
        rows.append(row)
    # rank over F_P
    r = 0; m = [list(x) for x in rows]; ncol = dV*dV; piv = []
    for c in range(ncol):
        p_ = None
        for i in range(r, len(m)):
            if m[i][c] % P: p_ = i; break
        if p_ is None: continue
        m[r], m[p_] = m[p_], m[r]
        inv = pow(m[r][c], P-2, P)
        m[r] = [(x*inv) % P for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] % P:
                f = m[i][c]; m[i] = [(a - f*b) % P for a, b in zip(m[i], m[r])]
        r += 1; piv.append(c)
        if r == len(m): break
    return dV, r

def rem8(n, N):
    return sum(len(syt(l))**2 for l in partitions(N) if len(l) <= n)

data = json.load(open('/tmp/rick-wip/proofs/wake308/cartan_results.json'))
print(f"{'pair':>7} {'dim V^N':>8} {'dim A (mine)':>13} {'Rick dim_A':>11} {'Remark 8':>9} {'sum C^A':>8}")
for e in data:
    n, N = e['n'], e['N']
    dV, dA = dim_A(n, N)
    s = sum(map(sum, e['cartan']))
    flag = "OK" if dA == e['dim_A'] == rem8(n, N) == s else "** MISMATCH **"
    print(f"({n},{N}) {dV:>8} {dA:>13} {e['dim_A']:>11} {rem8(n,N):>9} {s:>8}  {flag}")
