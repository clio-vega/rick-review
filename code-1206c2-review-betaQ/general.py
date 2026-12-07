"""Theorem `general` (thm:general) checked on all word pairs, from the tex's Def `rec`.

NOTE ON LABELS.  Def `rec` gives App(x,y) the entries N+1..N+L (N=|x|), while
switching labels the vacated outer cells with the Q(y)-entries 1..L.  So the
theorem as literally stated is off by the shift t -> t-N on the outer tableau.
We test the shifted (i.e. the intended) form, and also report whether the
literal form ever holds for N >= 1.
"""
import sys
from itertools import product as iproduct
import fresh as F

def App(x, y):
    """Q(xy) restricted to entries > N, as a dict cell -> N+j (literal Def rec)."""
    N = len(x)
    _, Q = F.PQ_of(tuple(x) + tuple(y))
    return {c: t for c, t in Q.items() if t > N}

def Pre(x, y):
    """Standard skew tableau on nu/mu from the chain sh P(x^(i) y)."""
    N = len(x)
    shapes = []
    for i in range(N + 1):
        suf = tuple(x)[N - i:] if i > 0 else ()
        shapes.append(F.shape_of(F.P_of(suf + tuple(y))))
    out = {}
    for i in range(1, N + 1):
        prev, cur = shapes[i - 1], shapes[i]
        newcell = None
        for r in range(len(cur)):
            if F.part(cur, r) > F.part(prev, r): newcell = (r, F.part(prev, r))
        assert newcell is not None, (x, y, i, prev, cur)
        out[newcell] = i
    return out, shapes[0], shapes[N]

def switch_standard(A, mu, B):
    """Switching of the standard pair (A on mu, B on nu/mu).  Process cells of A
    in decreasing entry; slide B inward into each; label the vacated outer cell
    with the A-entry.  Returns (inner, outer) = (new tableau on lambda, on nu/lambda)."""
    outer = dict(B); inner = {}
    for cell in sorted(A, key=lambda c: -A[c]):
        vac = F.slide_in(outer, cell)
        inner[vac] = A[cell]
    return outer, inner        # outer dict is now the inner tableau on lambda

def check(alphabets, maxlen):
    tot = ok_shift = ok_literal = 0
    ok_inner = 0
    bad = []
    for s in alphabets:
        words = []
        for L in range(1, maxlen + 1):
            words.extend(iproduct(range(1, s + 1), repeat=L))
        for x in words:
            N = len(x)
            prex0, _, lam = Pre(x, ())
            for y in words:
                tot += 1
                L = len(y)
                Py, Qy = F.PQ_of(y)
                mu = F.shape_of(Py)
                prexy, mu2, nu = Pre(x, y)
                assert mu2 == mu, (x, y, mu, mu2)
                innerT, outerT = switch_standard(Qy, mu, prexy)
                app = App(x, y)
                app_shift = {c: t - N for c, t in app.items()}
                if innerT == prex0: ok_inner += 1
                if outerT == app_shift and innerT == prex0: ok_shift += 1
                elif len(bad) < 5: bad.append((x, y))
                if outerT == app and innerT == prex0: ok_literal += 1
    print("thm:general  pairs=%d   shifted form: %d/%d   inner=Pre(x,0): %d/%d   LITERAL (unshifted App): %d/%d"
          % (tot, ok_shift, tot, ok_inner, tot, ok_literal, tot))
    if bad: print("   failures:", bad)
    return tot, ok_shift

if __name__ == "__main__":
    mx = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    alph = [2, 3, 4] if len(sys.argv) <= 2 else [int(sys.argv[2])]
    check(alph, mx)
