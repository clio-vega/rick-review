"""Fresh KT puzzle enumerator + independent LR counter (REVIEW 2026-12-01 c2).
Written from scratch; imports nothing from proofs/code-*.
Lattice points (a,b), a,b>=0, a+b<=n.  Up triangle U(a,b): (a,b),(a+1,b),(a,b+1).
Down triangle V(a,b): (a+1,b),(a,b+1),(a+1,b+1).  Edge labels 0,1,2 (2 = KT '10' edge).
"""
import itertools, functools
from collections import Counter, defaultdict

def E(p, q):
    return (p, q) if p <= q else (q, p)

def triangles(n):
    T = []
    for a in range(n):
        for b in range(n - a):
            p, q, r = (a, b), (a + 1, b), (a, b + 1)
            T.append(('U', (a, b), [E(p, q), E(q, r), E(r, p)]))  # ccw: bottom, diag, left
            if a + b <= n - 2:
                p, q, r = (a + 1, b), (a + 1, b + 1), (a, b + 1)
                T.append(('V', (a, b), [E(p, q), E(q, r), E(r, p)]))  # ccw: right, top, diag
    return T

def allowed(chir):
    base = [(0, 0, 0), (1, 1, 1)]
    t = (0, 1, 2) if chir == 0 else (0, 2, 1)
    rots = [t[k:] + t[:k] for k in range(3)]
    return set(base + rots)

def boundary_edges(n):
    """sides as (list of edges in traversal order, list of (from,to) vertices)"""
    s1 = [((k, 0), (k + 1, 0)) for k in range(n)]               # D1 = (1,0)
    s2 = [((n - k, k), (n - k - 1, k + 1)) for k in range(n)]   # D2 = (-1,1)
    s3 = [((0, n - k), (0, n - k - 1)) for k in range(n)]       # D3 = (0,-1)
    return [s1, s2, s3]

def enumerate_puzzles(n, chirU=0, chirV=0):
    """yield dict edge->label for every puzzle (boundary 0/1, any)."""
    T = triangles(n)
    okU, okV = allowed(chirU), allowed(chirV)
    bset = set(E(*e) for side in boundary_edges(n) for e in side)
    # order triangles row by row for good propagation
    T.sort(key=lambda t: (t[1][1], t[1][0], t[0]))
    lab = {}
    out = []
    def rec(k):
        if k == len(T):
            out.append(dict(lab)); return
        kind, _, edges = T[k]
        ok = okU if kind == 'U' else okV
        for trip in ok:
            good = True; newly = []
            for e, l in zip(edges, trip):
                if e in lab:
                    if lab[e] != l: good = False; break
                else:
                    if l == 2 and e in bset: good = False; break
                    lab[e] = l; newly.append(e)
            if good: rec(k + 1)
            for e in newly: del lab[e]
    rec(0)
    return out

def side_words(n, lab):
    return tuple(''.join(str(lab[E(*e)]) for e in side) for side in boundary_edges(n))

# ---------- independent LR coefficients (LR tableaux count) ----------
def lr_coeff(lam, mu, nu):
    """c^{nu}_{lam,mu}: # LR tableaux of shape nu/lam with content mu."""
    lam = list(lam) + [0] * (len(nu) - len(lam))
    if any(l > m for l, m in zip(lam, nu)) or len(lam) > len(nu): return 0
    if sum(nu) != sum(lam) + sum(mu): return 0
    rows = [(r, lam[r], nu[r]) for r in range(len(nu))]
    cells = [(r, c) for r, a, b in rows for c in range(a, b)]
    # fill row by row top-down (row 0 first, French bottom = row 0 longest);
    # reading word: rows from top (shortest, r large?) ... use English convention: row 0 is top.
    count = 0
    fill = {}
    order = [(r, c) for r in range(len(nu)) for c in range(nu[r] - 1, lam[r] - 1, -1)]  # right-to-left, top-to-bottom = reading word
    cont = [0] * (len(mu) + 1)
    def rec(k):
        nonlocal count
        if k == len(order):
            if all(cont[i] == mu[i] for i in range(len(mu))): count += 1
            return
        r, c = order[k]
        for v in range(len(mu)):
            if cont[v] >= mu[v]: continue
            if v > 0 and cont[v] + 1 > cont[v - 1]: continue  # lattice (reading word)
            if c + 1 < nu[r] and (r, c + 1) in fill and fill[(r, c + 1)] < v: continue  # rows weakly incr L->R
            if (c + 1 < nu[r]) and (r, c + 1) in fill and not (v <= fill[(r, c + 1)]): continue
            if r > 0 and c < nu[r - 1] and c >= lam[r - 1] and fill.get((r - 1, c), -1) >= v: continue  # cols strict
            fill[(r, c)] = v; cont[v] += 1
            rec(k + 1)
            del fill[(r, c)]; cont[v] -= 1
    rec(0)
    return count

def word_to_partition(w, one='1'):
    """partition from 01-word: for each 1, number of 0s before it; sorted decreasing."""
    z = 0; parts = []
    for ch in w:
        if ch == '0': z += 1
        else: parts.append(z)
    return tuple(sorted(parts, reverse=True))

if __name__ == '__main__':
    import sys
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    for cu, cv in itertools.product((0, 1), repeat=2):
        P = enumerate_puzzles(n, cu, cv)
        print('chir', cu, cv, 'puzzles', len(P))
