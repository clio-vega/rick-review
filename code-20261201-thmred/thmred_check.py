"""Fresh harness (REVIEW 2026-12-01) for Thm red, proofs/2026-11-30c2-Q585-K1-ACM-SL2.tex l.151-193."""
import sys, copy
from collections import Counter
sys.path.insert(0,'/home/clio/projects/proofs/code-1130-Q585-K1')
from common import mosaic_of, census          # engine layer: builds P from census
from readouts import readout                  # engine readout R_X(sgn,dir)
from flock import induced, box_of, unit_dir
from migrate import Board

# ---------- my own two-letter crystal code (bracket rule: a 1 matches an EARLIER unmatched 2)
def reading(T):
    """cells of T in reading order: rows top (max r) to bottom, each row west to east"""
    return sorted(T, key=lambda p: (-p[1], p[0]))
def unmatched_ones(T):
    stack = 0; out = []
    for p in reading(T):
        if T[p] == 2: stack += 1
        elif stack: stack -= 1
        else: out.append(p)
    return out                      # in reading order; 'rightmost' = last
def unmatched_twos(T):
    # a 2 is unmatched if no later 1 pairs with it: scan backwards
    stack = 0; out = []
    for p in reversed(reading(T)):
        if T[p] == 1: stack += 1
        elif stack: stack -= 1
        else: out.append(p)
    return out
def is_LR(T): return not unmatched_twos(T)       # lattice word <=> e_1 kills
def f1(T):
    u = unmatched_ones(T); assert u; T = dict(T); T[u[-1]] = 2; return T
def e1(T):
    u = unmatched_twos(T); assert u; T = dict(T); T[u[-1]] = 1; return T   # u[-1] = leftmost unmatched 2 (scan was backwards)
def revrot(T):
    return {(-c-1, -r-1): 3 - v for (c, r), v in T.items()}
def hw(T):
    while unmatched_twos(T): T = e1(T)
    return T
def normT(T):
    c0 = min(c for c, r in T); r0 = min(r for c, r in T)
    return tuple(sorted(((c-c0, r-r0), v) for (c, r), v in T.items()))

# ---------- my own sender
def send(board, cells):
    """migrate nest-A rhombi at A-cells `cells` in order, physical direction N_A; returns (board, landing tile ids, dst)"""
    b = copy.deepcopy(board); info = b.nest[0]; d = unit_dir(info['w'])
    tiles = []; dst = None
    for ij in cells:
        t = info['pos'].pop(ij)
        R, X, ij2, st = b.journey(t, 0, d)
        assert dst in (None, X); dst = X; tiles.append(R)
    return b, tiles, dst
def boxes(b, tiles, dst):
    E2, N2, _ = induced(b, dst, b.nest[0]['u'], b.nest[0]['w'])
    return [box_of(b, dst, b.tiles[R][1], E2, N2) for R in tiles]

N = int(sys.argv[1]); st = Counter(); bad = []
for lam, mu, nt, Tc, c in census(N):
    if len(lam) != 2: continue
    P = mosaic_of(Tc, nt); A = set(P.nest[0]['pos'])
    a = 1 + max(i for i, j in A); b = sum(1 for i, j in A if j == 1)
    assert A == {(i, 0) for i in range(a)} | {(i, 1) for i in range(b)}
    X = [(i, 1) for i in range(b-1, -1, -1)]                  # domino tops, east to west
    Ys = [(i, 0) for i in range(a-1, b-1, -1)]                # singles, east to west
    Wb = [(i, 0) for i in range(b-1, -1, -1)]                 # domino bottoms
    # T = R_ii(P) from the full run X . row0 (east to west)
    bP, tl, dst = send(P, X + Ys + Wb); L0 = boxes(bP, tl, dst)
    T = {p: (2 if k < b else 1) for k, p in enumerate(L0)}
    # cross-check with the engine readout R_A(+,N)
    _, Tro = readout(P, 0, +1, 'N'); st['T == readout(+,N)'] += (Tro == T)
    U = unmatched_ones(T); st['T LR'] += is_LR(T)
    xA = set(L0[:b]); S = set(T)
    for j in range(0, a-b+1):
        o = Ys[:j] + X + Ys[j:] + Wb
        bj, tj, dj = send(P, o); Lj = boxes(bj, tj, dj)
        Fj = set(Lj[:j+b])
        st['C_j n'] += 1
        Uj = set(U[len(U)-j:]) if j else set()
        ok = Fj == xA | Uj; st['C_j'] += ok
        if not ok: bad.append(('C', lam, mu, nt, j))
        if 0 < j < len(U):
            st['lesion rows'] += 1; st['lesion (leftmost) holds'] += (Fj == xA | set(U[:j]))
        if j == 0: continue
        # ---- the induction step at j, recomputed via the prefix mosaic M'
        Mp, tH, dH = send(P, Ys[:j-1])
        H = set(boxes(Mp, tH, dH)) if j > 1 else set()
        Ap = set(Mp.nest[0]['pos'])
        st['M nest A = (a-j+1,b)'] += Ap == {(i, 0) for i in range(a-j+1)} | {(i, 1) for i in range(b)}
        st['M nest B ideal'] += Board.is_ideal(set(Mp.nest[1]['pos'])) and Board.is_ideal(set(Mp.nest[2]['pos']))
        _, Tp = readout(Mp, 0, +1, 'N')                       # T' = R_ii(M'), independent code path
        Fprev = set(boxes(*send(P, Ys[:j-1] + X + Ys[j-1:] + Wb))[:j-1+b]) if True else None
        Z = {p: (2 if p in Fprev else 1) for p in S}
        st['H subset F_{j-1}'] += H <= Fprev
        st["T' == Z|S\\H (same frame)"] += Tp == {p: v for p, v in Z.items() if p not in H}
        st["T' LR content (a-j+1,b)"] += is_LR(Tp) and Counter(Tp.values()) == Counter({1: a-j+1, 2: b})
        st['Z == f^{j-1} T'] += Z == (lambda t: [t := f1(t) for _ in range(j-1)] and t or t)(T)
        # (L) on M' directly
        y = (a-j, 0); Xm = X
        b1, t1, d1 = send(Mp, [y] + Xm); shyX = set(boxes(b1, t1, d1))
        b2, t2, d2 = send(Mp, Xm); shX = set(boxes(b2, t2, d2))
        Up = unmatched_ones(Tp)
        okL = shyX == shX | {Up[-1]} and Up[-1] not in shX
        st['(L) on M\''] += okL
        st["p == j-th rightmost unmatched 1 of T"] += Up[-1] == U[len(U)-j]
        st['steps'] += 1
    # K1 end
    _, K = readout(P, 0, -1, 'S')
    st['K1: kappa == hw(revrot T)'] += normT(K) == normT(hw(revrot(T)))
    st['P'] += 1
print(dict(st)); print('bad', bad[:5])
