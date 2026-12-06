"""REVIEW 2026-12-06 c1 -- independent harness for Q585/H2.

Built from the printed definitions only (PV math/0408171 tab7.tex l.1160-1680,
HK math/0408114, and the H2 tex's Definition 1).  Imports NOTHING from
proofs/code-1205c2-Q585-H2/.

Conventions (ours = the H2 tex's):
  read(T) = rows bottom to top, each left to right;  b (x) c <-> read(b)read(c).
  crystal on words: letter i+1 = opening, letter i = closing;
  e_i raises the leftmost unmatched i+1, f_i lowers the rightmost unmatched i.
"""

# ----------------------------------------------------------------- partitions
def pad(p, n):
    return tuple(p) + (0,) * (n - len(p))

def parts_le(total, maxparts):
    """partitions of `total` with at most maxparts parts (no trailing zeros)"""
    out = []
    def rec(rem, mx, acc):
        if rem == 0:
            out.append(tuple(acc)); return
        if len(acc) == maxparts: return
        for first in range(min(rem, mx), 0, -1):
            rec(rem - first, first, acc + [first])
    rec(total, total, [])
    return out

def contains(outer, inner, n):
    o, i = pad(outer, n), pad(inner, n)
    return all(o[k] >= i[k] for k in range(n))

# ------------------------------------------------------------------ tableaux
def read_word(T):
    w = []
    for row in reversed(T):
        w.extend(row)
    return tuple(w)

def shape(T):
    return tuple(len(r) for r in T)

def ssyt(sh, n):
    """all SSYT of straight shape sh in the letters 1..n"""
    sh = tuple(x for x in sh if x)
    out = []
    def rec(i, prev, acc):
        if i == len(sh):
            out.append(tuple(acc)); return
        L = sh[i]
        def fill(j, row, lo):
            if j == L:
                rec(i + 1, tuple(row), acc + [tuple(row)]); return
            start = lo
            if prev is not None and j < len(prev):
                start = max(start, prev[j] + 1)
            for v in range(start, n + 1):
                fill(j + 1, row + [v], v)
        fill(0, [], 1)
    rec(0, None, [])
    return out

def canon(sh):
    """Can(mu) = u_mu: row i filled with the letter i"""
    return tuple(tuple([i + 1] * sh[i]) for i in range(len(sh)) if sh[i])

# ------------------------------------------------------- crystal on words
def unmatched(w, i):
    """(positions of unmatched i's, positions of unmatched (i+1)'s)"""
    opens, closes = [], []
    for p, x in enumerate(w):
        if x == i + 1:
            opens.append(p)
        elif x == i:
            if opens: opens.pop()
            else: closes.append(p)
    return closes, opens

def e_word(w, i):
    opens = unmatched(w, i)[1]
    if not opens: return None
    v = list(w); v[opens[0]] = i
    return tuple(v)

def f_word(w, i):
    closes = unmatched(w, i)[0]
    if not closes: return None
    v = list(w); v[closes[-1]] = i + 1
    return tuple(v)

def eps(w, i): return len(unmatched(w, i)[1])
def phi(w, i): return len(unmatched(w, i)[0])

def is_highest(w, n):
    return all(e_word(w, i) is None for i in range(1, n))

def is_lowest(w, n):
    return all(f_word(w, i) is None for i in range(1, n))

def wt(w, n):
    c = [0] * n
    for x in w: c[x - 1] += 1
    return tuple(c)

# ------------------------------------------------------------------- RSK
def rsk_insert(T, x):
    T = [list(r) for r in T]
    for row in T:
        j = None
        for k in range(len(row)):
            if row[k] > x:
                j = k; break
        if j is None:
            row.append(x)
            return tuple(tuple(r) for r in T)
        row[j], x = x, row[j]
    T.append([x])
    return tuple(tuple(r) for r in T)

def P_of(w):
    T = ()
    for x in w: T = rsk_insert(T, x)
    return T

# ------------------------------------------- xi on a word crystal component
_XI_CACHE = {}

def xi_component(w0, n):
    """dict word -> xi(word) on the component of w0, where xi is the unique
       bijection of the component with xi . e_i = f_{n-i} . xi."""
    key = (w0, n)
    if key in _XI_CACHE: return _XI_CACHE[key]
    comp = {w0}
    frontier = [w0]
    while frontier:
        w = frontier.pop()
        for i in range(1, n):
            for g in (e_word, f_word):
                u = g(w, i)
                if u is not None and u not in comp:
                    comp.add(u); frontier.append(u)
    hw = [w for w in comp if is_highest(w, n)]
    lw = [w for w in comp if is_lowest(w, n)]
    assert len(hw) == 1 and len(lw) == 1, ("component has %d hw, %d lw" % (len(hw), len(lw)))
    xi = {hw[0]: lw[0]}
    frontier = [hw[0]]
    while frontier:
        w = frontier.pop()
        for i in range(1, n):
            u = f_word(w, i)
            if u is None: continue
            v = e_word(xi[w], n - i)
            assert v is not None, "twisted map broke: e_{n-i} undefined"
            if u in xi:
                assert xi[u] == v, "xi inconsistent -- not a well-defined map"
            else:
                xi[u] = v; frontier.append(u)
    assert len(xi) == len(comp), "xi did not cover the component"
    for w in comp:
        _XI_CACHE[(w, n)] = xi
    return xi

def xi_word(w, n):
    return xi_component(w, n)[w]

def xi_tab(T, n):
    u = xi_word(read_word(T), n)
    R = P_of(u)
    assert read_word(R) == u, "xi of a tableau word is not a tableau word"
    return R

def lowest_of(w, n):
    """unique lowest weight element of the component (= xi(w) when w is highest)"""
    cur = w
    while True:
        for i in range(1, n):
            u = f_word(cur, i)
            if u is not None:
                cur = u; break
        else:
            return cur

# ------------------------------------------------------------- commutor C
def C_map(b, c, n):
    """C(b (x) c) = xi( xi(c) (x) xi(b) ); returns (c', b')."""
    xb, xc = xi_tab(b, n), xi_tab(c, n)
    w = read_word(xc) + read_word(xb)
    u = xi_word(w, n)
    m = sum(len(r) for r in xc)
    w1, w2 = u[:m], u[m:]
    c2, b2 = P_of(w1), P_of(w2)
    assert read_word(c2) == w1 and read_word(b2) == w2, "C output is not a tensor of tableaux"
    return c2, b2

# ------------------------------------------------------- skew tableaux (dicts)
def skew_cells(outer, inner, n):
    o, i = pad(outer, n), pad(inner, n)
    return [(r, c) for r in range(1, n + 1) for c in range(i[r - 1] + 1, o[r - 1] + 1)]

def skew_read(T, outer, inner, n):
    o, i = pad(outer, n), pad(inner, n)
    w = []
    for r in range(n, 0, -1):
        for c in range(i[r - 1] + 1, o[r - 1] + 1):
            w.append(T[(r, c)])
    return tuple(w)

def skew_is_ssyt(T, outer, inner, n):
    o, i = pad(outer, n), pad(inner, n)
    for (r, c) in skew_cells(outer, inner, n):
        if (r, c + 1) in T and T[(r, c)] > T[(r, c + 1)]: return False
        if (r + 1, c) in T and T[(r, c)] >= T[(r + 1, c)]: return False
    return True

def is_lattice(w, n):
    cnt = [0] * (n + 2)
    for x in w:
        cnt[x] += 1
        if x > 1 and cnt[x] > cnt[x - 1]: return False
    return True

def skew_content(T, n):
    c = [0] * n
    for v in T.values(): c[v - 1] += 1
    return tuple(c)

# --------------------------------------------------------------- beta_CM
def beta_CM(b, mu, nu, n):
    """b in SSYT(lam) with b (x) u_mu highest weight of weight nu.
       Output: the tableau on nu/mu whose row r holds k once per letter r in row k of b."""
    nu, mu = pad(nu, n), pad(mu, n)
    M = {}
    for k, row in enumerate(b, start=1):
        for x in row:
            M[(k, x)] = M.get((k, x), 0) + 1
    out = {}
    for r in range(1, n + 1):
        entries = []
        for k in range(1, n + 1):
            entries += [k] * M.get((k, r), 0)
        entries.sort()
        assert len(entries) == nu[r - 1] - mu[r - 1], ("beta_CM row length", r, entries, nu, mu)
        for j, v in enumerate(entries):
            out[(r, mu[r - 1] + j + 1)] = v
    return out

# -------------------------------------------------- Sigma (tableau switching)
def sigma_switch(T, outer, inner, n, tie_below=True):
    """Definition (Sigma) of the H2 tex.  T lives on outer/inner (= nu/mu);
       u_inner sits on `inner`.  Process the cells of `inner` by decreasing
       u-entry, equal entries right to left; slide T inward into each cell by
       jeu de taquin (tie: the cell below moves); label the vacated outer cell
       with the u-entry.  Returns (labels, newinner) with labels on outer/newinner."""
    o, i = pad(outer, n), pad(inner, n)
    cur = dict(T)                    # live entries of T
    occupied = set(cur)              # cells of the moving tableau
    labels = {}
    order = []
    for r in range(n, 0, -1):        # decreasing u_inner entry = bottom row first
        for c in range(i[r - 1], 0, -1):   # equal entries right to left
            order.append((r, c))
    for (hr, hc) in order:
        hole = (hr, hc)
        while True:
            right = (hole[0], hole[1] + 1)
            down = (hole[0] + 1, hole[1])
            vr = cur.get(right); vd = cur.get(down)
            if vr is None and vd is None:
                break
            if vr is None:
                mv = down
            elif vd is None:
                mv = right
            elif vd < vr:
                mv = down
            elif vr < vd:
                mv = right
            else:
                mv = down if tie_below else right
            cur[hole] = cur.pop(mv)
            hole = mv
        labels[hole] = hr            # u_inner entry of the starting cell is hr
    newinner = [0] * n
    for r in range(1, n + 1):
        k = 0
        while (r, k + 1) in cur: k += 1
        newinner[r - 1] = k
    return labels, tuple(newinner), cur

# ---------------------------------------------- PV recording matrices, gamma, tau
def rec_matrix(T, outer, inner, n, l):
    """c[i][j] = # of j's in row i of T;  c[i][0] = inner_i;  c[k][j]=0 for k>l."""
    inn = pad(inner, n)
    c = {}
    for i in range(1, l + 1):
        c[(i, 0)] = inn[i - 1] if i <= n else 0
        for j in range(1, l + 1):
            c[(i, j)] = 0
    for (r, col), v in T.items():
        c[(r, v)] = c.get((r, v), 0) + 1
    def get(i, j):
        if i < 1 or i > l: return 0
        return c.get((i, j), 0)
    return get

def gamma(T, outer, inner, n, l):
    """PV l.1599: d_{i,j} = sum_{q=0}^{l-j} c_{l-j+i,q} - sum_{q=0}^{l-j+1} c_{l-j+1+i,q}.
       Returns the straight tableau with recording matrix d (row i holds j with mult d_ij)."""
    c = rec_matrix(T, outer, inner, n, l)
    rows = []
    for i in range(1, l + 1):
        row = []
        for j in range(1, l + 1):
            d = sum(c(l - j + i, q) for q in range(0, l - j + 1)) \
              - sum(c(l - j + 1 + i, q) for q in range(0, l - j + 2))
            assert d >= 0, ("gamma: negative multiplicity", i, j, d)
            row += [j] * d
        if row: rows.append(tuple(row))
        else: break
    return tuple(rows)

def gamma_lesion_drop(T, outer, inner, n, l, drop_q):
    """LESION: drop the term q = drop_q from the SECOND (subtracted) sum."""
    c = rec_matrix(T, outer, inner, n, l)
    rows = []
    for i in range(1, l + 1):
        row = []
        for j in range(1, l + 1):
            qs = [q for q in range(0, l - j + 2) if q != drop_q]
            d = sum(c(l - j + i, q) for q in range(0, l - j + 1)) \
              - sum(c(l - j + 1 + i, q) for q in qs)
            if d < 0: return None
            row += [j] * d
        if row: rows.append(tuple(row))
        else: break
    return tuple(rows)

def tau_inv(B, n):
    """PV l.1612-1618: tau has e_{ij} = c_{ji}.  tau^{-1}(B): row j of the output
       holds i as often as row i of B holds j.  B straight of shape mu; output is
       a skew tableau (we return just the row lists, inner shape supplied by caller)."""
    E = {}
    for i, row in enumerate(B, start=1):
        for x in row:
            E[(i, x)] = E.get((i, x), 0) + 1
    rows = {}
    for (i, j), m in E.items():
        rows.setdefault(j, []).extend([i] * m)
    for j in rows: rows[j].sort()
    return rows   # dict rowindex -> sorted list of entries

def tau_inv_skew(B, outer, inner, n):
    rows = tau_inv(B, n)
    o, inn = pad(outer, n), pad(inner, n)
    out = {}
    for r in range(1, n + 1):
        entries = rows.get(r, [])
        assert len(entries) == o[r - 1] - inn[r - 1], ("tau^-1 row length", r, entries, outer, inner)
        for k, v in enumerate(entries):
            out[(r, inn[r - 1] + k + 1)] = v
    return out

# ------------------------------------------- BK moves / z_m (PV l.1206-1232)
def gt_pattern(T, m):
    """a[i][j] = number of entries <= j in row i (straight shape)."""
    a = {}
    for j in range(0, m + 1):
        for i in range(1, m + 2):
            row = T[i - 1] if i - 1 < len(T) else ()
            a[(i, j)] = sum(1 for x in row if x <= j)
    return a

def tab_from_gt(a, m):
    rows = []
    for i in range(1, m + 2):
        row = []
        for j in range(1, m + 1):
            row += [j] * (a[(i, j)] - a[(i, j - 1)])
        if row: rows.append(tuple(row))
    return tuple(rows)

def bk(T, r, m):
    """s_r on a straight tableau with m letters."""
    a = gt_pattern(T, m)
    def g(i, j):
        if j < 0: return 0
        if i < 1: return 10**9
        return a.get((i, j), 0)
    b = dict(a)
    for i in range(1, m + 2):
        b[(i, r)] = min(g(i, r + 1), g(i - 1, r - 1)) + max(g(i, r - 1), g(i + 1, r + 1)) - g(i, r)
    return tab_from_gt(b, m)

def z_m(T, m):
    """z_m = (s_1)(s_2 s_1)...(s_{m-1}...s_1), rightmost applied first."""
    cur = T
    for k in range(m - 1, 0, -1):     # rightmost (longest) group applied first
        for r in range(1, k + 1):
            cur = bk(cur, r, m)
    return cur

def t_rk(T, r, m):
    """t_{r,m-r} = (s_{m-r}...s_{m-1})...(s_2...s_{r+1})(s_1...s_r), rightmost first."""
    cur = T
    for start in range(1, m - r + 1):      # rightmost group (s_1...s_r) first
        for s in range(start + r - 1, start - 1, -1):
            cur = bk(cur, s, m)
    return cur

def z_amb(T, j, m):
    """z_j computed inside an ambient alphabet of size m (j <= m)."""
    cur = T
    for k in range(j - 1, 0, -1):
        for r in range(1, k + 1):
            cur = bk(cur, r, m)
    return cur

def shift(T, d):
    return tuple(tuple(x + d for x in row) for row in T)

# ----------------------------------------------- RSK with recording, and its inverse
def PQ_of(w):
    P = (); Q = ()
    for step, x in enumerate(w, start=1):
        P2 = rsk_insert(P, x)
        # the new cell is where the shapes differ
        sh1 = [len(r) for r in P]; sh2 = [len(r) for r in P2]
        r = next(i for i in range(len(sh2)) if i >= len(sh1) or sh2[i] != sh1[i])
        Qr = [list(row) for row in Q]
        while len(Qr) <= r: Qr.append([])
        Qr[r].append(step)
        P, Q = P2, tuple(tuple(row) for row in Qr)
    return P, Q

def rsk_inverse(P, Q):
    """recover the word w with (P(w),Q(w)) = (P,Q)."""
    P = [list(r) for r in P]; Q = [list(r) for r in Q]
    n = sum(len(r) for r in Q)
    out = []
    for step in range(n, 0, -1):
        r = next(i for i in range(len(Q)) if Q[i] and Q[i][-1] == step)
        Q[r].pop()
        x = P[r].pop()
        for i in range(r - 1, -1, -1):          # reverse bumping
            j = max(k for k in range(len(P[i])) if P[i][k] < x)
            P[i][j], x = x, P[i][j]
        out.append(x)
    return tuple(reversed(out))

def knuth_twisted_word(mu, n):
    """the unique v with P(v) = u_mu and Q(v) = std(u_mu) = U_mu."""
    umu = canon(pad(mu, n))
    U = std_of(umu)
    return rsk_inverse(umu, U)

def std_of(T):
    """standardisation: order cells by increasing entry, ties by increasing column."""
    cells = sorted(((T[i][j], j, i) for i in range(len(T)) for j in range(len(T[i]))))
    rank = {}
    for t, (v, j, i) in enumerate(cells, start=1): rank[(i, j)] = t
    return tuple(tuple(rank[(i, j)] for j in range(len(T[i]))) for i in range(len(T)))

def beta_Q(b, mu, nu, n, word=None, relabel=None):
    """std(beta_Q(b)) = Q(read(b).v) restricted to the cells added after step |lam|;
       beta_Q(b) destandardises it by  t |-> row of t in U_mu."""
    L = shape(b); a = sum(L)
    umu = canon(pad(mu, n))
    v = knuth_twisted_word(mu, n) if word is None else word
    P, Q = PQ_of(read_word(b) + v)
    if relabel is None:
        relabel = std_of(umu)
    rowof = {}
    for i, row in enumerate(relabel, start=1):
        for t in row: rowof[t] = i
    out = {}
    for i, row in enumerate(Q, start=1):
        for j, t in enumerate(row, start=1):
            if t > a: out[(i, j)] = rowof[t - a]
    return out
