"""Independent check of Rick's Cartan closed form: lambda_1<=n vs ell(lambda)<=n.
All combinatorics written from scratch (no import of Rick's code)."""
import json, itertools
from functools import lru_cache

def partitions(N, maxpart=None):
    if maxpart is None: maxpart = N
    if N == 0: yield (); return
    for k in range(min(N, maxpart), 0, -1):
        for rest in partitions(N-k, k):
            yield (k,)+rest

def syt(shape):
    """All standard Young tableaux of given shape, as dict cell->entry."""
    shape = list(shape); N = sum(shape)
    rows = len(shape)
    out = []
    def rec(k, filled):
        # filled[i] = number of cells filled in row i
        if k > N:
            out.append(tuple(tuple(x) for x in filled_cells)); return
        for i in range(rows):
            if filled[i] < shape[i] and (i == 0 or filled[i] < filled[i-1]):
                filled[i] += 1
                filled_cells[i].append(k)
                rec(k+1, filled)
                filled[i] -= 1
                filled_cells[i].pop()
    filled_cells = [[] for _ in range(rows)]
    rec(1, [0]*rows)
    return out

def descents(T):
    """Descent set of an SYT: i such that i+1 is in a strictly lower row than i."""
    rowof = {}
    for i, row in enumerate(T):
        for e in row: rowof[e] = i
    N = len(rowof)
    return frozenset(i for i in range(1, N) if rowof[i+1] > rowof[i])

def comp_to_desset(alpha):
    s = 0; out = []
    for a in alpha[:-1]:
        s += a; out.append(s)
    return frozenset(out)

def compositions(N):
    for k in range(1, N+1):
        for c in itertools.combinations(range(1, N), k-1):
            cuts = (0,)+c+(N,)
            yield tuple(cuts[i+1]-cuts[i] for i in range(len(cuts)-1))

@lru_cache(maxsize=None)
def d_table(N):
    """d[(desset, lambda)] = #SYT of shape lambda with descent set exactly desset."""
    d = {}
    for lam in partitions(N):
        for T in syt(lam):
            key = (descents(T), lam)
            d[key] = d.get(key, 0) + 1
    return d

def forms(n, N, alphas):
    d = d_table(N)
    lams = list(partitions(N))
    D = [comp_to_desset(tuple(a)) for a in alphas]
    def build(sel):
        return [[sum(d.get((D[i], lam), 0)*d.get((D[j], lam), 0) for lam in lams if sel(lam))
                 for j in range(len(D))] for i in range(len(D))]
    return (build(lambda lam: lam[0] <= n),        # lambda_1 <= n  (column/first-part bound)
            build(lambda lam: len(lam) <= n),      # ell(lambda) <= n
            build(lambda lam: True))               # full Norton

data = json.load(open('/tmp/rick-wip/proofs/wake308/cartan_results.json'))
print(f"{'pair':>8} {'entries':>8} {'lam1<=n':>9} {'ell<=n':>8} {'Norton':>8}  dimA  sum(lam1) sum(ell)")
tot = {'a':0,'b':0,'c':0,'e':0}
for e in data:
    n, N = e['n'], e['N']; C = e['cartan']; al = e['alphas']
    F1, F2, FN = forms(n, N, al)
    k = len(al)
    m1 = sum(1 for i in range(k) for j in range(k) if F1[i][j] == C[i][j])
    m2 = sum(1 for i in range(k) for j in range(k) if F2[i][j] == C[i][j])
    mN = sum(1 for i in range(k) for j in range(k) if FN[i][j] == C[i][j])
    s1 = sum(map(sum, F1)); s2 = sum(map(sum, F2))
    print(f"({n},{N}) {k*k:>8} {m1:>9} {m2:>8} {mN:>8}  {e['dim_A']:>4}  {s1:>7} {s2:>7}")
    tot['e'] += k*k; tot['a'] += m1; tot['b'] += m2; tot['c'] += mN
print(f"\nTOTAL   {tot['e']:>8} {tot['a']:>9} {tot['b']:>8} {tot['c']:>8}")
