"""Puzzle -> mosaic via the Z^4 lift (Purbhoo 0705.1184 sec 2.4), exact in Z[zeta_12].
Fresh code for REVIEW 2026-12-01 c2."""
from zeta import mul, add, sub, neg, smul, zpow, to_c, ZERO, ONE
from puzzles import E, boundary_edges, triangles
D = [(1, 0), (-1, 1), (0, -1)]          # side directions D_1, D_2, D_3 (lattice)
def emb(v):                              # triangular lattice -> Z[zeta]: p + q*zeta^2
    p, q = v; return add(smul(p, ONE), smul(q, zpow(2)))
class Geo:
    def __init__(self, eps):
        self.eps = eps; self.rot = zpow(eps)
    def phi(self, a, b):                 # a,b in Z^2 (triangular lattice)
        return add(emb(a), mul(self.rot, emb(b)))
SWAP = [False]
def lift(n, lab):
    """Z^4 lift of every lattice point: dict point -> (a,b)."""
    adj = {}
    for e, l in lab.items():
        if l == 2: continue
        p, q = e
        adj.setdefault(p, []).append((q, l)); adj.setdefault(q, []).append((p, l))
    L = {(0, 0): ((0, 0), (0, 0))}; st = [(0, 0)]
    while st:
        p = st.pop(); a, b = L[p]
        for q, l in adj[p]:
            d = (q[0] - p[0], q[1] - p[1])
            na, nb = (a, (b[0] + d[0], b[1] + d[1])) if l == (0 if SWAP[0] else 1) else ((a[0] + d[0], a[1] + d[1]), b)
            if q in L:
                assert L[q] == (na, nb), 'lift inconsistent'
            else:
                L[q] = (na, nb); st.append(q)
    return L
def area2(poly):  # twice signed area, float
    pts = [to_c(p) for p in poly]
    return sum((pts[i].conjugate() * pts[(i + 1) % len(pts)]).imag for i in range(len(pts)))
class Mosaic:
    """tiles: list of (kind, tuple of exact vertices ccw-or-whatever). nests: s -> dict cell->tileid"""
    pass
def build(n, lab, geo):
    L = lift(n, lab)
    P = lambda pt: geo.phi(*L[pt])
    tiles = []
    # triangles 000/111 and rhombi (pairs of 012 triangles across the 2-edge)
    tri2 = {}
    for kind, base, edges in triangles(n):
        labs = [lab[e] for e in edges]
        verts = []
        for e in edges:
            for v in e:
                if v not in verts: verts.append(v)
        if labs in ([0, 0, 0], [1, 1, 1]):
            # vertices in ccw lattice order
            a, b = base
            vs = [(a, b), (a + 1, b), (a, b + 1)] if kind == 'U' else [(a + 1, b), (a + 1, b + 1), (a, b + 1)]
            tiles.append(['T', [P(v) for v in vs]])
        else:
            e2 = edges[labs.index(2)]
            tri2.setdefault(e2, []).append((kind, base))
    for e2, pair in tri2.items():
        assert len(pair) == 2, '2-edge not shared by two triangles'
        (k1, (a, b)), _ = pair if pair[0][0] == 'U' else pair[::-1]
        # rhombus: U(a,b) + V(a,b) share the diagonal (a+1,b)-(a,b+1) [if diag]; else other configs
        pts = set()
        for k, (x, y) in pair:
            vs = [(x, y), (x + 1, y), (x, y + 1)] if k == 'U' else [(x + 1, y), (x + 1, y + 1), (x, y + 1)]
            pts |= set(vs)
        quad = [v for v in pts if v not in e2]
        p, q = e2
        cyc = [p, quad[0], q, quad[1]]
        tiles.append(['S', [P(v) for v in cyc]])
    # nests
    corners = [(0, 0), (n, 0), (0, n)]
    nests = []; frames = []
    for s, side in enumerate(boundary_edges(n)):
        word = ''.join(str(lab[E(*e)] ^ (1 if SWAP[0] else 0)) for e in side)
        m0, m1 = word.count('0'), word.count('1')
        Ap = L[corners[s]]
        X = add(geo.phi(*Ap), geo.phi((m0 * D[s][0], m0 * D[s][1]), (0, 0)))
        u = neg(geo.phi(D[s], (0, 0))); w = geo.phi((0, 0), D[s])
        o = 0; heights = {}; zc = 0
        for ch in word:
            if ch == '1': o += 1
            else:
                zc += 1; heights[m0 - zc] = o
        cells = {(i, j) for i in range(m0) for j in range(heights[i])}
        frames.append(dict(X=X, u=u, w=w, m0=m0, m1=m1, word=word))
        nests.append(cells)
    return tiles, nests, frames
def cell_poly(fr, i, j):
    X, u, w = fr['X'], fr['u'], fr['w']
    p = add(X, add(smul(i, u), smul(j, w)))
    return [p, add(p, u), add(add(p, u), w), add(p, w)]
def hexagon(frames):
    pts = []
    for fr in frames:
        pts.append(add(fr['X'], smul(fr['m0'], fr['u'])))  # A'_s
        pts.append(fr['X'])                                 # A_s
    return pts  # A'_1 A_1 A'_2 A_2 A'_3 A_3 ? (A'_{s+1} = X_s + m1 w_s)
def validate(n, lab, geo):
    tiles, nests, frames = build(n, lab, geo)
    for s, fr in enumerate(frames):  # chain closes
        nxt = frames[(s + 1) % 3]
        assert add(fr['X'], smul(fr['m1'], fr['w'])) == add(nxt['X'], smul(nxt['m0'], nxt['u'])), 'hexagon chain'
    allpolys = [t[1] for t in tiles] + [cell_poly(frames[s], i, j) for s in range(3) for (i, j) in nests[s]]
    ar = [area2(p) for p in allpolys]
    H = hexagon(frames)
    return ar, area2(H), tiles, nests, frames
