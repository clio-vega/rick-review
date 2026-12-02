"""REVIEW 2026-12-02 c2: cold-read harness for Thm c2one (one A-send = one slide) and Prop c2rig / INV.
Fresh code. Imports only the engine layer (common.py -> readouts/migrate); none of PROVE's code-1202c2 files.

T    : tiling(N.Inv_G.(c->B)) == tiling(N.(e->B).Inv_G') and equal B-landings, for ARBITRARY census N, ideal nu < theta,
       standard G on theta/nu, outer corner c of nu.  (G',e) = forward slide (hole takes the smaller neighbour).
LMAX : same with the hole taking the LARGER neighbour.     LONE : hole moves at most one step.
R    : on M^g (C-flock read out into A), B-landing of an A-corner e is K - e;  INV: decreasing std-g C-sends give back M.
Usage: python3 -I coldread.py T <maxsize> [cap]   |   python3 -I coldread.py R <maxsize> [minsize]
"""
import sys, copy, itertools, random
sys.path.insert(0, '/home/clio/projects/proofs/code-1130-Q585-K1')
from common import *            # engine: mosaic_of, census, unique_flock, migrate_flock, unit_dir
from collections import Counter

def tiling(b):
    return frozenset((k, frozenset(vs)) for k, vs in b.tiles.values())

def send(b, ij, which):
    """send nest-A cell ij; which='B' -> direction w_A, 'C' -> direction u_A. Returns (dest nest, landing cell)."""
    info = b.nest[0]
    d = unit_dir(info['w'] if which == 'B' else info['u'])
    t = info['pos'].pop(ij)
    R, X, ij2, _ = b.journey(t, 0, d)
    return X, ij2

def is_ideal(S):
    return all(((i - 1, j) in S or i == 0) and ((i, j - 1) in S or j == 0) for (i, j) in S)

def ideals_below(theta):
    th = sorted(theta)
    for r in range(len(th)):
        for sub in itertools.combinations(th, r):
            s = set(sub)
            if is_ideal(s): yield frozenset(s)

def std_skew(theta, nu):
    """all standard fillings of theta/nu, increasing along east (i+1,j) and north (i,j+1)"""
    cells = sorted(set(theta) - set(nu)); m = len(cells); out = []
    def rec(G, k):
        if k > m: out.append(dict(G)); return
        for c in cells:
            if c in G: continue
            i, j = c
            if ((i - 1, j) in theta and (i - 1, j) not in nu and (i - 1, j) not in G): continue
            if ((i, j - 1) in theta and (i, j - 1) not in nu and (i, j - 1) not in G): continue
            G[c] = k; rec(G, k + 1); del G[c]
    rec({}, 1); return out

def corners(S):
    return [c for c in S if (c[0] + 1, c[1]) not in S and (c[0], c[1] + 1) not in S]

def slide(G, c, rule='min'):
    """forward slide of standard skew G into hole c. Returns (G', vacated cell, number of moves)."""
    G = dict(G); h = c; moves = 0
    while True:
        nb = [x for x in ((h[0] + 1, h[1]), (h[0], h[1] + 1)) if x in G]
        if not nb or (rule == 'one' and moves == 1): return G, h, moves
        x = (min if rule != 'max' else max)(nb, key=lambda q: G[q])
        G[h] = G.pop(x); h = x; moves += 1

def inv(b, G):
    for d in sorted(G, key=lambda q: -G[q]):
        X, _ = send(b, d, 'C'); assert X == 2, X

def run_T(maxsize, cap):
    st = Counter(); rnd = random.Random(1202)
    for lam, mu, nt, T, _ in census(maxsize):
        N0 = mosaic_of(T, nt); theta = frozenset(N0.nest[0]['pos'])
        if not theta: continue
        st['boards'] += 1
        for nu in ideals_below(theta):
            Gs = std_skew(theta, nu)
            if len(Gs) > cap: Gs = rnd.sample(Gs, cap)
            for G in Gs:
                for c in corners(nu):
                    L = copy.deepcopy(N0); inv(L, G); XL, landL = send(L, c, 'B')
                    res = {}
                    for rule in ('min', 'max', 'one'):
                        G2, e, mv = slide(G, c, rule)
                        G2 = {q: v for q, v in G2.items()}  # G' lives on (theta - e) / (nu - c)
                        try:
                            R = copy.deepcopy(N0); XR, landR = send(R, e, 'B'); inv(R, G2)
                            res[rule] = (tiling(R) == tiling(L), landR == landL and XR == XL == 1, e, G2, mv)
                        except (RuntimeError, AssertionError, KeyError):
                            if rule == 'min': raise          # the true branch must never get stuck
                            st['lesion %s ill-formed/stuck' % rule] += 1
                            res[rule] = (False, False, e, G2, mv)
                    st['T n'] += 1
                    st['T tiling'] += res['min'][0]; st['T landing'] += res['min'][1]
                    if not (res['min'][0] and res['min'][1]):
                        st['T FAIL'] += 1
                        if st['T FAIL'] <= 3: print('FAIL', lam, mu, nt, sorted(nu), G, c, flush=True)
                    if (res['max'][2], res['max'][3]) != (res['min'][2], res['min'][3]):
                        st['LMAX informative'] += 1; st['LMAX pass'] += res['max'][0] and res['max'][1]
                    if res['min'][4] >= 2:
                        st['LONE informative'] += 1; st['LONE pass'] += res['one'][0] and res['one'][1]
                    st['moves=%d' % res['min'][4]] += 1
                    # LWC: well-formed wrong variant -- true slide, but into ANOTHER corner c2 of nu
                    for c2 in corners(nu):
                        if c2 == c: continue
                        G3, e3, _ = slide(G, c2)
                        R = copy.deepcopy(N0); XR, landR = send(R, e3, 'B'); inv(R, G3)
                        st['LWC n'] += 1; st['LWC pass'] += tiling(R) == tiling(L) and landR == landL
                    st['C-nest nonempty in N'] += bool(N0.nest[2]['pos'])
    return st

def readout(M):
    b = copy.deepcopy(M); u, w = b.nest[2]['u'], b.nest[2]['w']
    E_ = tuple(-a for a in u); N_ = tuple(-a for a in w)
    fl = unique_flock(b, 2, E_, N_)
    dst, out, *_ = migrate_flock(b, 2, fl, E_, N_, 'S')
    assert dst == 0
    g = {ij: out[t] for ij, t in b.nest[0]['pos'].items() if t in out}
    return b, g

def run_R(maxsize, minsize):
    st = Counter(); Ks = Counter()
    for lam, mu, nt, T, _ in census(maxsize, minsize):
        M = mosaic_of(T, nt)
        if not M.nest[0]['pos'] or not M.nest[2]['pos']: continue
        Mg, g = readout(M)
        st['boards'] += 1; st['C empty in M^g'] += not Mg.nest[2]['pos']
        # INV: decreasing standard order of g (equal values: larger i first, i.e. reverse of left-to-right)
        order = sorted(g, key=lambda q: (g[q], q[0]))
        B = copy.deepcopy(Mg)
        for q in reversed(order):
            X, _ = send(B, q, 'C'); assert X == 2
        st['INV'] += tiling(B) == tiling(M)
        # RIG: K - e for every outer corner of nest A in M^g; infer K from the first corner, test the rest + lesions
        theta = set(Mg.nest[0]['pos']); Kset = set(); trans = set()
        for e in corners(theta):
            B = copy.deepcopy(Mg); X, land = send(B, e, 'B'); assert X == 1
            Kset.add((land[0] + e[0], land[1] + e[1])); trans.add((land[0] - e[0], land[1] - e[1]))
        st['RIG one K'] += len(Kset) == 1; st['translation lesion one t'] += len(trans) == 1
        if len(corners(theta)) >= 2: st['RIG informative (>=2 corners)'] += 1
        K = next(iter(Kset)); rnd = random.Random(len(theta))
        for walk in range(10):           # history independence: random B-send walks from M^g
            B = copy.deepcopy(Mg)
            while B.nest[0]['pos']:
                e = rnd.choice(corners(set(B.nest[0]['pos'])))
                X, land = send(B, e, 'B'); st['RIG walk n'] += 1
                st['RIG walk K-e'] += X == 1 and land == (K[0] - e[0], K[1] - e[1])
        Ks[(tuple(sorted(Kset)), len(nt), tuple(nt))] += 1
    return st, Ks

if __name__ == '__main__':
    mode, n = sys.argv[1], int(sys.argv[2])
    if mode == 'T':
        print(dict(run_T(n, int(sys.argv[3]) if len(sys.argv) > 3 else 6)))
    else:
        st, Ks = run_R(n, int(sys.argv[3]) if len(sys.argv) > 3 else 1)
        print(dict(st)); print(list(Ks.items())[:12])
