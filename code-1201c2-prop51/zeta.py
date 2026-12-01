"""Exact arithmetic in Z[zeta], zeta = exp(i pi/6), basis (1,z,z^2,z^3), z^4 = z^2 - 1."""
import math
def mul(p, q):
    r = [0] * 7
    for i in range(4):
        if p[i]:
            for j in range(4):
                r[i + j] += p[i] * q[j]
    # reduce z^6 = -1? use z^4 = z^2 - 1 iteratively from top
    for k in (6, 5, 4):
        c = r[k]
        if c:
            r[k] = 0; r[k - 2] += c; r[k - 4] -= c
    return tuple(r[:4])
def add(p, q): return tuple(a + b for a, b in zip(p, q))
def sub(p, q): return tuple(a - b for a, b in zip(p, q))
def neg(p): return tuple(-a for a in p)
def smul(k, p): return tuple(k * a for a in p)
ONE = (1, 0, 0, 0); Z = (0, 1, 0, 0); ZERO = (0, 0, 0, 0)
def zpow(k):
    k %= 12; r = ONE
    for _ in range(k): r = mul(r, Z)
    return r
_c = complex(math.cos(math.pi / 6), math.sin(math.pi / 6))
_B = [1, _c, _c ** 2, _c ** 3]
def to_c(p): return sum(a * b for a, b in zip(p, _B))
assert abs(to_c(zpow(4)) - _c ** 4) < 1e-12 and zpow(12) == ONE and zpow(6) == neg(ONE)
