import itertools, sys
from collections import Counter
from puzzles import enumerate_puzzles, side_words, lr_coeff, word_to_partition
n = int(sys.argv[1])
P = enumerate_puzzles(n, 0, 0)
cnt = Counter(side_words(n, p) for p in P)
def part(w, rev=False):
    w = w[::-1] if rev else w
    return word_to_partition(w)
def comp(p, d, m):  # complement in d x m box
    p = list(p) + [0] * (d - len(p))
    return tuple(sorted([m - x for x in p], reverse=True))
best = None
for revs in itertools.product((False, True), repeat=3):
  for which in range(3):  # which side gets complemented as 'nu^vee'
    bad = 0; tot = 0
    for (w1, w2, w3), c in cnt.items():
        d = w1.count('1'); m = n - d
        ps = [part(w, r) for w, r in zip((w1, w2, w3), revs)]
        ps = [tuple(list(p) + [0] * (d - len(p))) for p in ps]
        nu = comp(ps[which], d, m); others = [ps[k] for k in range(3) if k != which]
        lam = tuple(x for x in others[0] if x); mu = tuple(x for x in others[1] if x)
        nuu = tuple(x for x in nu if x)
        tot += 1
        if lr_coeff(lam, mu, nuu) != c: bad += 1
    # zero-count boundaries with nonzero LR?
    if bad == 0:
        print('convention OK', revs, which, 'boundaries', tot)
