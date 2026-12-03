"""Q3 probe: at reverse state (L_j,R_j), 1<=j<m, the forward step-j hexagon G_j is a tile set of L_j containing R_j.
Is G_j the competitor that makes the reverse step's tie-break load-bearing? Count (tie used, G_j passes d*-x-rule).
Also record R_j's class (A-class (0,1) = degenerate) at tie steps. Engine only."""
import sys, copy
sys.path.insert(0, '/home/clio/projects/proofs/code-1130-Q585-K1')
from common import census, mosaic_of
import migrate as MG
from flock import unit_dir
from collections import Counter
st = Counter()
def outer(S): return [c for c in S if (c[0]+1, c[1]) not in S and (c[0], c[1]+1) not in S]
def xr(d, vs_all, vsR):
    x = lambda P: (MG.G.phi(P)*d.conjugate()).real
    return min(x(P) for P in vs_all) >= min(x(P) for P in vsR) - 1e-9
for lam, mu, nt, T0, cc in census(int(sys.argv[1]), 1):
    b0 = mosaic_of(T0, nt)
    for x in outer(set(b0.nest[0]['pos'])):
        for tag, df, db in (('B', b0.nest[0]['w'], b0.nest[1]['u']), ('C', b0.nest[0]['u'], b0.nest[2]['w'])):
            b = copy.deepcopy(b0); d = unit_dir(df); dstar = unit_dir(db)
            R = b.nest[0]['pos'].pop(x)
            # forward, recording G_j vertex sets and R_j vertices
            Gs = []; Rs = []
            orig = b.remove; cur = []
            def rm(t): kv = orig(t); cur.append(kv[1]); return kv
            b.remove = rm
            while True:
                vs = b.tiles[R][1]; stop = None
                for X, info in enumerate(b.nest):
                    if X == 0: continue
                    ij = b.packed_at(info, vs)
                    if ij is not None and ij not in info['pos'] and b.is_ideal(set(info['pos']) | {ij}): stop = (X, ij)
                if stop: info = b.nest[stop[0]]; info['pos'][stop[1]] = R; break
                Rs.append(vs); cur.clear(); R = b.step(R, d); Gs.append([v for vs_ in cur for v in vs_])
            del b.remove
            m = len(Gs); Y, y = stop
            # reverse
            R = b.nest[Y]['pos'].pop(y)
            for k in range(m):
                j = m - k
                t0 = MG.Global_ties[0]; vsR = b.tiles[R][1]
                if j < m:
                    gp = xr(dstar, Gs[j], vsR)
                else: gp = None
                R = b.step(R, dstar); tie = MG.Global_ties[0] > t0
                st[(tag, 'tie', tie, 'G_j passes d* xrule', gp)] += 1
for k in sorted(st, key=str): print(st[k], k)
