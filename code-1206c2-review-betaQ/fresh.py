"""
REVIEW 2026-12-06 c2 -- INDEPENDENT harness for proofs/2026-12-06-Q585-betaQ-switching.tex.

Written from Definition `objects` and Definition `rec` of that tex alone.
Imports nothing from proofs/code-1206-Q585-betaQ/, code-1112c2-Q585/ or
code-1205c2-Q585-H2/.  Conventions: cells are (r,c), r,c >= 0, row 0 on top;
partitions are tuples of positive parts.
"""
from itertools import product as iproduct
from functools import lru_cache

# ---------------------------------------------------------------- partitions

def partitions(n, maxparts=None, maxpart=None):
    """All partitions of n (tuples, weakly decreasing, positive parts)."""
    if maxpart is None: maxpart = n
    if maxparts is None: maxparts = n
    if n == 0: return [()]
    out = []
    for first in range(min(n, maxpart), 0, -1):
        if maxparts < 1: break
        for rest in partitions(n - first, maxparts - 1, first):
            out.append((first,) + rest)
    return out

def conj(lam):
    if not lam: return ()
    return tuple(sum(1 for p in lam if p > c) for c in range(lam[0]))

def part(lam, i):
    """i-th part, 0-indexed, 0 past the end."""
    return lam[i] if i < len(lam) else 0

def cells(lam):
    return [(r, c) for r in range(len(lam)) for c in range(lam[r])]

def skew_cells(nu, mu):
    return [(r, c) for r in range(len(nu)) for c in range(part(mu, r), nu[r])]

def shape_of(T):
    """shape of a tableau given as list of rows."""
    return tuple(len(r) for r in T if len(r) > 0)

# ------------------------------------------------- row and column insertion

def row_insert(T, a):
    """T <- a.  Returns (new tableau, cell added).  T is a list of rows."""
    T = [row[:] for row in T]
    r = 0
    while True:
        if r == len(T):
            T.append([a]); return T, (r, 0)
        row = T[r]
        j = None
        for i, v in enumerate(row):
            if v > a: j = i; break
        if j is None:
            row.append(a); return T, (r, len(row) - 1)
        a, row[j] = row[j], a
        r += 1

def col_insert(T, z):
    """z -> T.  z enters column 0 and bumps the topmost entry >= z."""
    T = [row[:] for row in T]
    c = 0
    while True:
        rows_with_c = [i for i in range(len(T)) if len(T[i]) > c]
        found = None
        for i in rows_with_c:
            if T[i][c] >= z: found = i; break
        if found is None:
            r = len(rows_with_c)
            if r == len(T): T.append([z])
            else:
                assert len(T[r]) == c, (T, z, c, r)
                T[r].append(z)
            return T, (r, c)
        z, T[found][c] = T[found][c], z
        c += 1

def row_insert_route(T, a):
    """Row-bumping route: list of cells where a bump occurs, then the new cell."""
    T = [row[:] for row in T]
    route = []; r = 0
    while True:
        if r == len(T):
            T.append([a]); return route, (r, 0), T
        row = T[r]
        j = None
        for i, v in enumerate(row):
            if v > a: j = i; break
        if j is None:
            row.append(a); return route, (r, len(row) - 1), T
        route.append((r, j))
        a, row[j] = row[j], a
        r += 1

def col_insert_route(T, z):
    """Column-bumping route: cells where a bump occurs, then the new cell."""
    T = [row[:] for row in T]
    route = []; c = 0
    while True:
        rows_with_c = [i for i in range(len(T)) if len(T[i]) > c]
        found = None
        for i in rows_with_c:
            if T[i][c] >= z: found = i; break
        if found is None:
            r = len(rows_with_c)
            if r == len(T): T.append([z])
            else: T[r].append(z)
            return route, (r, c), T
        route.append((found, c))
        z, T[found][c] = T[found][c], z
        c += 1

def P_of(w):
    T = []
    for a in w: T, _ = row_insert(T, a)
    return T

def PQ_of(w):
    """RSK insertion and recording tableaux. Q as dict cell -> label (1-based)."""
    T = []; Q = {}
    for j, a in enumerate(w):
        T, cell = row_insert(T, a)
        Q[cell] = j + 1
    return T, Q

def inv_rsk(P, Q):
    """Inverse RSK: given P (list of rows) and Q (dict cell->label 1..n), return the word."""
    P = [row[:] for row in P]
    n = len(Q)
    inv = {v: k for k, v in Q.items()}
    assert len(inv) == n
    w = [None] * n
    for t in range(n, 0, -1):
        (r, c) = inv[t]
        assert len(P[r]) == c + 1, "Q entry %d not at a corner of P" % t
        x = P[r].pop()
        if len(P[r]) == 0: P.pop()
        for i in range(r - 1, -1, -1):
            # reverse row insertion into row i: rightmost entry < x
            j = None
            for k in range(len(P[i]) - 1, -1, -1):
                if P[i][k] < x: j = k; break
            assert j is not None
            x, P[i][j] = P[i][j], x
        w[t - 1] = x
    return tuple(w)

# ---------------------------------------------------------------- words

def content(w, n):
    return tuple(sum(1 for a in w if a == i + 1) for i in range(n))

def is_lattice(w, n):
    """Every suffix has #i >= #(i+1) for all i (Yamanouchi)."""
    cnt = [0] * (n + 2)
    for a in reversed(w):
        cnt[a] += 1
        for i in range(1, n + 1):
            if cnt[i] < cnt[i + 1]: return False
    return True

# ---------------------------------------------------------------- SSYT

def ssyt(lam, n):
    """All semistandard Young tableaux of shape lam with entries in [n]."""
    if not lam: yield []; return
    rows = len(lam)
    def build(r, acc):
        if r == rows: yield [row[:] for row in acc]; return
        L = lam[r]
        prev = acc[r - 1] if r > 0 else None
        def fill(c, row):
            if c == L:
                acc.append(row[:]); yield from build(r + 1, acc); acc.pop(); return
            lo = row[c - 1] if c > 0 else 1
            if prev is not None: lo = max(lo, prev[c] + 1)
            for v in range(lo, n + 1):
                row.append(v); yield from fill(c + 1, row); row.pop()
        yield from fill(0, [])
    yield from build(0, [])

def canon(lam):
    """u_lam = Can(lam): row k (1-based) filled with k's."""
    return [[r + 1] * lam[r] for r in range(len(lam))]

def U(lam):
    """U_lam = std(u_lam): row superstandard. dict cell -> label."""
    out = {}; t = 1
    for r in range(len(lam)):
        for c in range(lam[r]):
            out[(r, c)] = t; t += 1
    return out

def reading_word(T):
    """rows bottom to top, each left to right."""
    w = []
    for r in range(len(T) - 1, -1, -1): w.extend(T[r])
    return tuple(w)

def std_skew(F):
    """Standardise a filling F (dict cell->value): order by increasing value,
    ties by increasing column.  Returns dict cell -> 1..|F|."""
    order = sorted(F, key=lambda rc: (F[rc], rc[1]))
    return {rc: i + 1 for i, rc in enumerate(order)}

# ---------------------------------------------------------------- the three objects

def beta_CM(b, lam, mu, nu):
    """Filling of nu/mu: row r (0-indexed) gets entry k+1 once for every
    letter r+1 in row k of b.  Entries of a row weakly increasing."""
    out = {}
    for r in range(len(nu)):
        vals = []
        for k in range(len(b)):
            vals.extend([k + 1] * sum(1 for x in b[k] if x == r + 1))
        vals.sort()
        lo = part(mu, r)
        assert len(vals) == nu[r] - lo, ("beta_CM row length mismatch", lam, mu, nu, r)
        for i, v in enumerate(vals): out[(r, lo + i)] = v
    return out

@lru_cache(maxsize=None)
def word_v(mu):
    """THE word v with P(v) = u_mu and Q(v) = U_mu."""
    return inv_rsk(canon(mu), U(mu))

def row_in_U(mu, t):
    """1-based row index of t in U_mu."""
    s = 0
    for i, p in enumerate(mu):
        s += p
        if t <= s: return i + 1
    raise AssertionError

def beta_Q(b, lam, mu, nu):
    """S = Q(rd(b).v) restricted to entries > m, destandardised along U_mu."""
    m = sum(lam)
    v = word_v(mu)
    w = reading_word(b) + v
    _, Q = PQ_of(w)
    out = {}
    for cell, t in Q.items():
        if t > m: out[cell] = row_in_U(mu, t - m)
    return out

def slide_in(outer, h):
    """One inward jdt slide of `outer` (dict cell->value, mutated) into hole h.
    Hole takes the smaller of right and lower neighbour; ties: the lower moves.
    Returns the vacated cell."""
    r, c = h
    while True:
        right = outer.get((r, c + 1)); down = outer.get((r + 1, c))
        if right is None and down is None: return (r, c)
        if right is None: pick = (r + 1, c)
        elif down is None: pick = (r, c + 1)
        else: pick = (r + 1, c) if down <= right else (r, c + 1)
        outer[(r, c)] = outer.pop(pick)
        r, c = pick

def Sigma(T, mu, tie_lower=True, order=None):
    """Tableau switching of (u_mu on mu, T on nu/mu): process cells of mu by
    decreasing u_mu-entry, equal entries right to left; label the vacated outer
    cell with the u_mu-entry of the cell processed.  Returns (outer, inner)."""
    outer = dict(T)
    if order is None:
        order = sorted(cells(mu), key=lambda rc: (-rc[0], -rc[1]))
    inner = {}
    for (r, c) in order:
        vac = _slide_in_tie(outer, (r, c), tie_lower)
        inner[vac] = r + 1          # the u_mu-entry of the processed cell
    return inner, outer             # inner lives on nu/lambda, outer on lambda

def _slide_in_tie(outer, h, tie_lower):
    r, c = h
    while True:
        right = outer.get((r, c + 1)); down = outer.get((r + 1, c))
        if right is None and down is None: return (r, c)
        if right is None: pick = (r + 1, c)
        elif down is None: pick = (r, c + 1)
        else:
            if tie_lower: pick = (r + 1, c) if down <= right else (r, c + 1)
            else:         pick = (r + 1, c) if down <  right else (r, c + 1)
        outer[(r, c)] = outer.pop(pick)
        r, c = pick

def Sigma_outer(T, mu, **kw):
    """The filling of nu/lambda produced by Sigma (the labels on vacated cells)."""
    return Sigma(T, mu, **kw)[0]

def Sigma_inner(T, mu, **kw):
    return Sigma(T, mu, **kw)[1]

# ---------------------------------------------------------------- LR tableaux / c^nu_{lam mu}

def lr_tableaux(nu, lam, mu):
    """LR skew tableaux of shape nu/lam with content mu: semistandard, reading
    word a lattice word.  Returns list of dicts."""
    sc = skew_cells(nu, lam)
    n = len(mu)
    out = []
    def rec(i, F):
        if i == len(sc):
            # reading word lattice?
            w = []
            for r in range(len(nu) - 1, -1, -1):
                for c in range(part(lam, r), nu[r]):
                    w.append(F[(r, c)])
            if is_lattice(tuple(w), n) and content(tuple(w), n) == mu:
                out.append(dict(F))
            return
        (r, c) = sc[i]
        lo = 1
        if (r, c - 1) in F: lo = max(lo, F[(r, c - 1)])
        elif c > part(lam, r): lo = 1
        if (r - 1, c) in F: lo = max(lo, F[(r - 1, c)] + 1)
        for v in range(lo, n + 1):
            F[(r, c)] = v; rec(i + 1, F); del F[(r, c)]
    rec(0, {})
    return out

def c_lr(nu, lam, mu):
    return len(lr_tableaux(nu, lam, mu))

# ---------------------------------------------------------------- hypothesis set

def hypothesis_set(lam, mu, nu, n):
    """b in SSYT(lam) with rd(b).rd(u_mu) highest weight of weight nu."""
    rw_mu = reading_word(canon(mu))
    out = []
    for b in ssyt(lam, n):
        w = reading_word(b) + rw_mu
        if content(w, n) != tuple(part(nu, i) for i in range(n)): continue
        if not is_lattice(w, n): continue
        out.append(b)
    return out
