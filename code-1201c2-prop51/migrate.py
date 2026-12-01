"""Purbhoo sec 3.1 migration, implemented from the paper's text (REVIEW 2026-12-01 c2).
Tie rule (where Purbhoo's 'unique minimal hexagon' fails): the hexagon must contain the tile
across the horizontal edge of the rhombus at its leftmost vertex (registry tie-break-interpretation)."""
import itertools
from zeta import mul, add, sub, smul, zpow, to_c
from mosaic import build, cell_poly, Geo, hexagon
EPS = 1e-9
def ekey(p, q): return (p, q) if p <= q else (q, p)
class Board:
    def __init__(self, n, lab, geo):
        tiles, nests, frames = build(n, lab, geo)
        self.frames = frames
        self.T = {}
        self.nest = [dict() for _ in range(3)]  # s -> {cell: tid}
        k = 0
        for kind, vs in tiles:
            self.T[k] = (kind, tuple(vs)); k += 1
        for s in range(3):
            for c in sorted(nests[s]):
                self.T[k] = ('R', tuple(cell_poly(frames[s], *c))); self.nest[s][c] = k; k += 1
        self.cellmap = {}
        for s, fr in enumerate(frames):
            for i in range(fr['m0']):
                for j in range(fr['m1']):
                    self.cellmap[frozenset(cell_poly(fr, i, j))] = (s, (i, j))
        self.rebuild_edges()
        self.check_tiling()
    def edges_of(self, tid):
        vs = self.T[tid][1]; return [ekey(vs[i], vs[(i + 1) % len(vs)]) for i in range(len(vs))]
    def rebuild_edges(self):
        self.E = {}
        for t in self.T:
            for e in self.edges_of(t): self.E.setdefault(e, set()).add(t)
    def check_tiling(self):
        hexpts = hexagon(self.frames)
        # every edge in <=2 tiles; edges in 1 tile lie on the hexagon boundary
        bd = [e for e, ts in self.E.items() if len(ts) == 1]
        assert all(len(ts) <= 2 for ts in self.E.values()), 'edge in >2 tiles'
        assert len(bd) == sum(fr['m0'] + fr['m1'] for fr in self.frames), ('boundary edge count', len(bd))
    def nbrs(self, t):
        out = set()
        for e in self.edges_of(t): out |= self.E[e]
        out.discard(t); return out
def xr(p, dc): return (to_c(p) * dc.conjugate()).real
def yr(p, dc): return (to_c(p) * dc.conjugate()).imag
def connected_sets(B, r, size=4):
    """all connected tile sets of given size containing r"""
    res = set(); start = frozenset([r])
    frontier = {start}
    for _ in range(size - 1):
        nf = set()
        for S in frontier:
            adj = set()
            for t in S: adj |= B.nbrs(t)
            for t in adj - S: nf.add(S | {t})
        frontier = nf
    return frontier
def boundary_cycle(B, S):
    cnt = {}
    for t in S:
        for e in B.edges_of(t): cnt[e] = cnt.get(e, 0) + 1
    bd = [e for e, c in cnt.items() if c == 1]
    adj = {}
    for p, q in bd:
        adj.setdefault(p, []).append(q); adj.setdefault(q, []).append(p)
    if any(len(v) != 2 for v in adj.values()): return None
    start = bd[0][0]; cyc = [start]; prev = None; cur = start
    while True:
        a, b = adj[cur]; nxt = a if a != prev else b
        if nxt == start: break
        cyc.append(nxt); prev, cur = cur, nxt
        if len(cyc) > len(bd): return None
    if len(cyc) != len(bd): return None
    return cyc
def rot_about(p, g6, k):   # rotate p by zeta^k about centre g6/6; return exact or None
    q = add(g6, mul(zpow(k), sub(smul(6, p), g6)))
    if any(c % 6 for c in q): return None
    return tuple(c // 6 for c in q)
class Stuck(Exception): pass
def candidates(B, r, dc):
    xmin = min(xr(p, dc) for p in B.T[r][1])
    out = []
    for S in connected_sets(B, r):
        kinds = sorted(B.T[t][0] for t in S if t != r)
        if kinds != ['S', 'T', 'T']: continue
        if any(xr(p, dc) < xmin - EPS for t in S for p in B.T[t][1]): continue
        cyc = boundary_cycle(B, S)
        if cyc is None or len(cyc) != 6: continue
        g6 = tuple(sum(c) for c in zip(*cyc))
        cs = set(cyc)
        typ = None
        if all(rot_about(p, g6, 6) in cs for p in cyc): typ = ('a', [6])
        elif all(rot_about(p, g6, 4) in cs for p in cyc): typ = ('b', [4, 8])
        if typ is None: continue
        out.append((S, g6, typ))
    return out, xmin
def hv(d, dc):
    c = to_c(d) * dc.conjugate(); return abs(c.imag) < EPS or abs(c.real) < EPS
def apply(B, r, cand, dc, log):
    S, g6, (typ, ks) = cand
    good = []
    for k in ks:
        nv = tuple(rot_about(p, g6, k) for p in B.T[r][1])
        if typ == 'a' or any(hv(sub(nv[(i + 1) % 4], nv[i]), dc) for i in range(4)): good.append(k)
    if len(good) != 1: raise Stuck('type-b rotation ambiguous %s' % good)
    k = good[0]
    for t in S:
        kind, vs = B.T[t]; B.T[t] = (kind, tuple(rot_about(p, g6, k) for p in vs))
    B.rebuild_edges()
    log.append(typ)
def tie_filter(B, r, cands, dc, xmin):
    vs = B.T[r][1]
    left = [p for p in vs if abs(xr(p, dc) - xmin) < EPS]
    if len(left) != 1: raise Stuck('leftmost vertex not unique at tie')
    v = left[0]
    hedges = [ekey(v, q) for q in vs if q != v and abs(yr(q, dc) - yr(v, dc)) < EPS and ekey(v, q) in set(B.edges_of(r))]
    if len(hedges) != 1: raise Stuck('no unique horizontal edge at leftmost vertex (%d)' % len(hedges))
    across = B.E[hedges[0]] - {r}
    if len(across) != 1: raise Stuck('no tile across')
    a = next(iter(across))
    keep = [c for c in cands if a in c[0]]
    if len(keep) != 1: raise Stuck('tie rule leaves %d' % len(keep))
    return keep[0]
def packed(B, r, src):
    key = frozenset(B.T[r][1])
    if key not in B.cellmap: return None
    s, (i, j) = B.cellmap[key]
    if s == src or (i, j) in B.nest[s]: return None
    if i > 0 and (i - 1, j) not in B.nest[s]: return None
    if j > 0 and (i, j - 1) not in B.nest[s]: return None
    return s, (i, j)
def journey(B, src, cell, direction, stats, maxsteps=2000):
    """move the rhombus at nest src cell in plane direction 'direction' (exact) until packed."""
    i, j = cell
    assert cell in B.nest[src] and (i + 1, j) not in B.nest[src] and (i, j + 1) not in B.nest[src], 'not an outer corner'
    r = B.nest[src].pop(cell)
    dc = to_c(direction); dc = dc / abs(dc)
    log = []
    for _ in range(maxsteps):
        p = packed(B, r, src)
        if p is not None:
            s, c = p; B.nest[s][c] = r
            stats['steps'] = stats.get('steps', 0) + len(log)
            return s, c
        cands, xmin = candidates(B, r, dc)
        if not cands: raise Stuck('no candidate hexagon')
        if len(cands) > 1:
            stats['ties'] = stats.get('ties', 0) + 1
            c = tie_filter(B, r, cands, dc, xmin)
        else: c = cands[0]
        apply(B, r, c, dc, log)
    raise Stuck('no termination')
