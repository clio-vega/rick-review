"""Fresh Sigma for the H1 cold read (REVIEW 2026-12-05 c2). Written from the definition; imports nothing from
switch.py / rot.py. Input X: dict French (c,r)->value on nu/mu. Internally English (row, col) = (r, c)."""
def to_eng(X): return {(r,c):v for (c,r),v in X.items()}
def to_fr(Y): return {(c,r):v for (r,c),v in Y.items()}
def jdt_in(Y, hole):
    Y=dict(Y); h=hole
    while True:
        R=(h[0],h[1]+1); D=(h[0]+1,h[1])
        if R in Y and D in Y: nxt = D if Y[D]<=Y[R] else R
        elif R in Y: nxt=R
        elif D in Y: nxt=D
        else: return Y,h
        Y[h]=Y.pop(nxt); h=nxt
def sigma(X, mu):
    Y=to_eng(X); out={}
    for r in reversed(range(len(mu))):
        for c in reversed(range(mu[r])):
            assert (r,c) not in Y
            Y,e=jdt_in(Y,(r,c)); out[e]=r+1
    # rectified Y must be a straight-shape tableau; returned for checks
    return to_fr(Y), to_fr(out)
def tnorm(T):
    if not T: return frozenset()
    c0=min(c for c,r in T); r0=min(r for c,r in T)
    return frozenset(((c-c0,r-r0),v) for (c,r),v in T.items())
def is_ss(T):  # French: rows weak increasing to the east, columns strict upward
    return all(((c+1,r) not in T or T[(c+1,r)]>=v) and ((c,r+1) not in T or T[(c,r+1)]>v) for (c,r),v in T.items())
