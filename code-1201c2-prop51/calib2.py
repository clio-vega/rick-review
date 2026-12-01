import itertools, sys
from puzzles import enumerate_puzzles, lr_coeff
def parts_in_box(d, m):
    for p in itertools.combinations_with_replacement(range(m, -1, -1), d):
        yield tuple(x for x in p if x)
def comp(p, d, m):
    p = list(p) + [0] * (d - len(p)); return tuple(x for x in sorted([m - x for x in p], reverse=True) if x)
for n in range(1, int(sys.argv[1]) + 1):
    tot = 0
    for d in range(n + 1):
        m = n - d; B = list(parts_in_box(d, m))
        for a, b, c in itertools.product(B, repeat=3):
            tot += lr_coeff(a, b, comp(c, d, m))
    print(n, 'sum c =', tot, 'puzzles =', len(enumerate_puzzles(n, 0, 0)))
