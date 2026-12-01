from puzzles import enumerate_puzzles
import mosaic
from mosaic import Geo, validate, area2
from zeta import to_c
import sys
n = int(sys.argv[1])
def sq_ok(t):
    if t[0] != 'S': return True
    p = [to_c(v) for v in t[1]]
    return all(abs(((p[(i+1)%4]-p[i]).conjugate()*(p[(i+2)%4]-p[(i+1)%4])).real) < 1e-9 for i in range(4))
for cu in (0, 1):
  P = enumerate_puzzles(n, cu, cu)
  for sw in (False, True):
    mosaic.SWAP[0] = sw
    for eps in (1, -1):
        good = 0
        for lab in P:
            ar, H, tiles, nests, frames = validate(n, lab, Geo(eps))
            ok = abs(sum(abs(a) for a in ar) - abs(H)) < 1e-9 and all(sq_ok(t) for t in tiles)
            # puzzle tiles all same orientation sign (triangles are lattice-ccw)
            tri = [area2(t[1]) for t in tiles if t[0] == 'T']
            ok = ok and len(set(a > 0 for a in tri)) <= 1
            good += ok
        print('chir', cu, 'swap', sw, 'eps', eps, 'valid', good, '/', len(P))
