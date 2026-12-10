"""ITEM 2(c), self-contained nondegeneracy.  Avoids citing Markov-Krein moment theory, which I
have NOT read first-hand.  Elementary replacement:

CLAIM.  Let D be a law on [0,1] whose support contains 4 distinct points x_1<...<x_4 each
carrying positive mass.  Then there is a signed measure nu on {x_1..x_4} with
   int dnu = int x dnu = int x^2 dnu = 0   and   int x^3 dnu != 0,
so D + t nu is a probability law on [0,1] for all small |t|, with m_1 and m_2 (hence phibar)
UNCHANGED and m_3 (hence rho_3) moving linearly in t.  Therefore the set of laws with given
(m_1,m_2) and varying rho_3 is a nondegenerate interval: codimension exactly 2, free
direction m_3.  No moment-cone theorem needed.

PROOF that nu exists: the 4x4 Vandermonde on (1,x,x^2,x^3) is nonsingular, so the 3 linear
constraints have a 1-dimensional solution space on which int x^3 dnu != 0 (if it vanished too,
nu would be killed by all of 1,x,x^2,x^3, forcing nu = 0).  Verified below in exact rationals.
"""
from fractions import Fraction as F

def kernel_4pt(xs):
    """solve for nu on 4 atoms with int 1 dnu = int x dnu = int x^2 dnu = 0, exactly."""
    # nu = (n1,n2,n3,n4); solve the 3x4 system by Cramer on the 4 cofactors of the
    # Vandermonde rows (1, x, x^2) -> nu_i = (-1)^i * det of the 3x3 minor omitting column i
    def det3(m):
        return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])
              - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
              + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
    rows = [[F(1)]*4, [x for x in xs], [x*x for x in xs]]
    nu = []
    for i in range(4):
        cols = [j for j in range(4) if j != i]
        minor = [[rows[r][c] for c in cols] for r in range(3)]
        nu.append((-1)**i * det3(minor))
    return nu

xs = [F(0), F(1,4), F(1,2), F(1)]
nu = kernel_4pt(xs)
print('atoms      :', [str(x) for x in xs])
print('nu         :', [str(n) for n in nu])
for r in range(4):
    s = sum(n*x**r for n, x in zip(nu, xs))
    tag = '  <-- must be 0' if r < 3 else '  <-- must be NONZERO'
    print('  int x^%d dnu = %-10s %s' % (r, s, tag))
assert all(sum(n*x**r for n,x in zip(nu,xs)) == 0 for r in range(3))
assert sum(n*x**3 for n,x in zip(nu,xs)) != 0
print('  => kernel exists and separates m_3.  EXACT.')

print()
# instantiate on a base law supported on those 4 atoms, and move t
base = [F(1,4)]*4
m = lambda w: [sum(wi*x**r for wi,x in zip(w,xs)) for r in (1,2,3)]
m1,m2,m3 = m(base)
pb = (m2-m1**2)/(m1-m1**2)
print('base law: uniform on %s' % [str(x) for x in xs])
print('  m1=%s m2=%s m3=%s  phibar=%s  rho_3=%s' % (m1,m2,m3,pb,m3/m1**3))
print()
print('  %-10s %-34s %-10s %-10s %-12s' % ('t','weights','m1','m2','rho_3'))
scale = max(abs(n) for n in nu)
for t in (F(-1,8), F(-1,16), F(0), F(1,16), F(1,8)):
    w = [b + t*n/scale/4 for b,n in zip(base,nu)]
    if any(x < 0 for x in w): print('   t=%s  infeasible' % t); continue
    a1,a2,a3 = m(w)
    print('  %-10s %-34s %-10s %-10s %-12s' %
          (t, [str(x) for x in w], a1, a2, a3/a1**3))
print()
print('  m1 and m2 CONSTANT across the family (so phibar is constant); rho_3 moves.')
print('  Nondegeneracy at Lyra-endorsed point (m1,m2)=(1/2,3/8) is additionally witnessed')
print('  OUTRIGHT by D3 (rho_3=5/2) and D4 (rho_3=9/4), exact rationals, no perturbation.')
