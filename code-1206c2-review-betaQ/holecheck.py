"""Direct test of eq:hole -- the engine of thm:general's induction -- and of the
entry-by-entry form of a jdt slide asserted in that proof."""
import sys
from itertools import product as iproduct
import fresh as F
from general import Pre

def scan_slide(outer, h):
    """The tex's entry-by-entry slide: scan entries 1,2,... and move an entry
    into the current hole exactly when its cell is the right or the lower
    neighbour of the hole.  Returns (vacated cell, holes after each entry,
    resulting filling)."""
    out = dict(outer); r, c = h
    holes = [(r, c)]
    for t in range(1, len(outer) + 1):
        cell = None
        for k, v in out.items():
            if v == t: cell = k; break
        if cell is not None and (cell == (r, c + 1) or cell == (r + 1, c)):
            out[(r, c)] = out.pop(cell); r, c = cell
        holes.append((r, c))
    return (r, c), holes, out

def newcell(small, big):
    for r in range(max(len(big), 1)):
        if F.part(big, r) > F.part(small, r): return (r, F.part(small, r))
    return None

def run(maxlen, alphabets=(2, 3, 4)):
    tot = scan_ok = hole_ok = 0
    bad = []
    for s in alphabets:
        words = []
        for L in range(1, maxlen + 1):
            words.extend(iproduct(range(1, s + 1), repeat=L))
        for x in words:
            N = len(x)
            for y in words:
                tot += 1
                prexy, mu, nu = Pre(x, y)
                prebar, mubar, nubar = Pre(x, y[:-1])
                e = newcell(mubar, mu)
                ref = dict(prexy); vac1 = F.slide_in(ref, e)
                vac2, holes, got = scan_slide(prexy, e)
                if vac1 == vac2 and got == ref: scan_ok += 1
                else: bad.append(('scan', x, y, vac1, vac2))
                # ---- eq:hole
                alpha, alphap = [], []
                for i in range(N + 1):
                    suf = tuple(x)[N - i:] if i else ()
                    alpha.append(F.shape_of(F.P_of(suf + tuple(y[:-1]))))
                    alphap.append(F.shape_of(F.P_of(suf + tuple(y))))
                ok = all(holes[i] == newcell(alpha[i], alphap[i]) for i in range(N + 1))
                if ok and holes[N] == newcell(nubar, nu) and got == prebar: hole_ok += 1
                else: bad.append(('eq:hole', x, y))
    print("pairs=%d" % tot)
    print("  entry-by-entry slide == usual jdt rule (cell + filling)   %d/%d" % (scan_ok, tot))
    print("  eq:hole  h_i = alpha^+_i / alpha_i, h_N = f, output=Pre   %d/%d" % (hole_ok, tot))
    if bad: print("  failures:", bad[:4], " total", len(bad))
    else: print("  no failures")

run(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
