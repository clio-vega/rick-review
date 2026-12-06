"""REVIEW 2026-12-06 c1: DK's array condensation, typed from the PUBLISHED
Danilov-Koshevoy, Izvestiya 72:4 (2008) 689-716, section 2 (facts 1-5), p.691-692.

Purpose: the H2 tex's caveat (i) says DK's Theorem 4 rests on two facts from the
unread survey [umn] = [3] = DK, "Arrays and the combinatorics of Young tableaux",
Russian Math. Surveys 60:2 (2005) 269-334.  One of them -- S a = D(*a) -- is
DEFINITIONAL in [3] ("Let us clarify the meaning of Sa. By the definition in [3],
this is D(*a)", published p.712).  The other -- D U a = D a, cited as [3] 5.10 in
Lemma 1's proof -- is also ASSERTED by DK themselves in section 2 fact 3
("As above, we can define an upper-condensation operator U. Then DUa = Da").
That one is a finite identity on arrays.  Here we check it.

Array a = tuple of n tuples of length m;  a[i-1][j-1] = a(i,j), i = column, j = row.
"""
import itertools, random

def T(a):
    return tuple(zip(*a))

def star(a):
    """*a(i,j) = a(n+1-i, m+1-j)"""
    return tuple(tuple(reversed(row)) for row in reversed(a))

def _betas(a, j):
    """beta_0..beta_n for the pair of rows (j, j+1), 1-indexed j"""
    n = len(a)
    b = [0]
    for i in range(1, n + 1):
        s1 = sum(a[k - 1][j] for k in range(1, i + 1))        # row j+1  (0-idx j)
        s2 = sum(a[k - 1][j - 1] for k in range(1, i))        # row j    (0-idx j-1)
        b.append(s1 - s2)
    return b

def D_j(a, j):
    """stabilised D_j: move mass from row j+1 up into row j until D_j-tight."""
    a = [list(r) for r in a]
    n = len(a)
    while True:
        b = _betas(tuple(tuple(r) for r in a), j)
        mx = max(b[1:])
        if mx <= 0:
            return tuple(tuple(r) for r in a)
        istar = next(i for i in range(1, n + 1) if b[i] == mx)
        assert a[istar - 1][j] >= 1, "illegal D_j move"
        a[istar - 1][j] -= 1
        a[istar - 1][j - 1] += 1

def D(a, order=None):
    """down-condensation: iterate D_j, j = 1..m-1, to a fixed point."""
    m = len(a[0])
    js = list(range(1, m)) if order is None else order
    while True:
        prev = a
        for j in js:
            a = D_j(a, j)
        if a == prev:
            return a

def U(a):
    """upper condensation.  U_j = * D_{m-j} *, so U = * D *."""
    return star(D(star(a)))

def L(a):
    return T(D(T(a)))

def R(a):
    return T(U(T(a)))

def is_D_tight(a):
    m = len(a[0])
    return all(max(_betas(a, j)[1:]) <= 0 for j in range(1, m))

def is_L_tight(a):
    return is_D_tight(T(a))

def strip(p):
    p = list(p)
    while p and p[-1] == 0: p.pop()
    return tuple(p)

def shape_L(a):
    """L-shape = column sums of La"""
    l = L(a)
    return tuple(sum(l[i][j] for j in range(len(l[0]))) for i in range(len(l)))

def shape_D(a):
    """D-shape = row sums of Da"""
    d = D(a)
    return tuple(sum(d[i][j] for i in range(len(d))) for j in range(len(d[0])))

# --------------------------------------------------------------------- tests
def all_arrays(n, m, hi):
    for flat in itertools.product(range(hi + 1), repeat=n * m):
        yield tuple(tuple(flat[i * m:(i + 1) * m]) for i in range(n))

def rnd(n, m, hi, rng):
    return tuple(tuple(rng.randint(0, hi) for _ in range(m)) for _ in range(n))

if __name__ == '__main__':
    import sys
    res = {}
    def bump(k, ok):
        a, b = res.get(k, (0, 0))
        res[k] = (a + (1 if ok else 0), b + 1)

    # exhaustive small
    for (n, m, hi) in [(2, 2, 3), (3, 3, 2), (2, 3, 2), (3, 2, 2), (4, 2, 1), (2, 4, 1), (3,4,1), (4,3,1)]:
        for a in all_arrays(n, m, hi):
            da = D(a)
            bump('D a is D-tight', is_D_tight(da))
            bump('D D a = D a', D(da) == da)
            bump('[3] 5.10 / fact 3:  D U a = D a', D(U(a)) == da)
            bump('col sums preserved by D',
                 [sum(r) for r in a] == [sum(r) for r in da])
            bump('D-shape non-increasing',
                 all(shape_D(a)[k] >= shape_D(a)[k+1] for k in range(m-1)))
            bump('[3] Thm 4.2:  L D a = D L a', L(D(a)) == D(L(a)))
            bump('[3] fact 4:  D-shape = L-shape',
                 strip(shape_D(a)) == strip(shape_L(a)))
            # order-independence of D (Prop 5.9 uniqueness)
            if m == 3:
                bump('D independent of the order of D_j', D(a, order=[2,1]) == da)
            if m == 4:
                bump('D independent of the order of D_j',
                     D(a, order=[3,2,1]) == da and D(a, order=[2,3,1]) == da)
    # random bigger
    rng = random.Random(20261206)
    for _ in range(4000):
        n = rng.randint(2, 6); m = rng.randint(2, 6); hi = rng.randint(1, 5)
        a = rnd(n, m, hi, rng)
        da = D(a)
        bump('[3] 5.10 / fact 3:  D U a = D a  (random)', D(U(a)) == da)
        bump('[3] Thm 4.2:  L D a = D L a  (random)', L(D(a)) == D(L(a)))
        bump('D independent of the order of D_j  (random)',
             D(a, order=list(range(m - 1, 0, -1))) == da)
        bump('[3] fact 4:  D-shape = L-shape  (random)', strip(shape_D(a)) == strip(shape_L(a)))
    for k in sorted(res):
        ok, tot = res[k]
        print('%-50s %d/%d' % (k, ok, tot))
