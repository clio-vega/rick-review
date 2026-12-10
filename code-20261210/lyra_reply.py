"""ITEM 2, REVIEW 2026-12-10.  Verification for the reply to Lyra (UID 1015/1016).

(a) delta and m*, the omission she asked for
(b) FKG: does a class-mixture of 1-D latents escape association?  WITNESS + CLOSURE
(c) the dimension argument she asked for, replacing "712 grid hits"
"""
from fractions import Fraction as F
import itertools, math, random

print('='*74)
print('(a)  delta, kappa, m*  --  the stated omission')
print('='*74)
lam = F(1,2); eps = F(5,100); delta = 2*eps**2
kappa = (1 + lam*(1-2*delta)) / (1 - lam*(1+2*delta))
print('  eps = %s, delta = 2 eps^2 = %s = %s' % (eps, delta, float(delta)))
print('  kappa = (1+lam(1-2d))/(1-lam(1+2d)) = %s = %.6f' % (kappa, float(kappa)))
alpha = F(1,20)
mstar = math.log(1/float(alpha))/math.log(float(kappa))
print('  m* = log(1/alpha)/log kappa = log 20 / log %.4f = %.6f' % (float(kappa), mstar))
print('  Lyra reports kappa = 3.0202 and m* = 2.7103 -> %s / %s'
      % ('MATCH' if abs(float(kappa)-3.0202)<5e-5 else 'MISMATCH',
         'MATCH' if abs(mstar-2.7103)<5e-4 else 'MISMATCH'))
# what truncation buys: breakdown sample size
print()
print('  Truncation: per-flip multiplier kappa(lam); adversary budget m = eta*N.')
print('  Breakdown N_0(eta,lam) = ceil( m*(lam) / eta ),  m*(lam)=log(1/alpha)/log kappa(lam)')
print('  small-lam: log kappa(lam) = 2 lam + O(lam^2)  =>  N_0 ~ log(1/alpha)/(2 eta lam)')
print('   %-10s %-12s %-12s %-14s %s' % ('lam','kappa','log kappa','m*(lam)','N_0 at eta=0.01'))
for L in (F(1,2), F(1,4), F(1,10), F(1,100), F(1,1000)):
    kp = (1 + L*(1-2*delta))/(1 - L*(1+2*delta))
    lk = math.log(float(kp)); ms = math.log(20)/lk
    print('   %-10s %-12.6f %-12.6f %-14.4f %d   [2lam=%.6f]'
          % (L, float(kp), lk, ms, math.ceil(ms/0.01), 2*float(L)))

print()
print('='*74)
print('(b)  FKG / class mixture.  WITNESS: crossing profiles break association')
print('='*74)
# each class: k=3 items, conditionally independent given a (here degenerate) 1-D latent
# class 1 easy on item 1, hard on item 2;  class 2 the reverse  == CROSSING
cls = [(F(1,2), (F(9,10), F(1,10), F(1,2))),
       (F(1,2), (F(1,10), F(9,10), F(1,2)))]
def mixture_moments(cls):
    EX = [sum(w*p[i] for w,p in cls) for i in range(3)]
    EXX = {}
    for i,j in itertools.combinations(range(3),2):
        EXX[(i,j)] = sum(w*p[i]*p[j] for w,p in cls)
    Eall = sum(w*p[0]*p[1]*p[2] for w,p in cls)
    return EX, EXX, Eall
EX, EXX, Eall = mixture_moments(cls)
print('  class 1 p = (9/10, 1/10, 1/2);  class 2 p = (1/10, 9/10, 1/2);  w = 1/2 each')
print('  each class is conditionally independent given a 1-D latent => each is ASSOCIATED')
for (i,j),v in EXX.items():
    cov = v - EX[i]*EX[j]
    print('    Cov(X_%d,X_%d) = %s - %s*%s = %s = %+.4f  %s'
          % (i+1,j+1,v,EX[i],EX[j],cov,float(cov),'<-- NEGATIVE' if cov<0 else ''))
rho3 = Eall / (EX[0]*EX[1]*EX[2])
print('    rho_3 = E[all correct]/prod E = %s = %.6f   %s'
      % (rho3, float(rho3), '<-- BELOW 1, sub-independence' if rho3<1 else ''))
print('  => a class mixture of associated 1-D latent models is NOT associated.  Lyra is right.')

print()
print('  CLOSURE (the thing she asked whether she was missing):')
print('  if the class profiles do NOT cross -- sup_theta p_i^(1) <= inf_theta p_i^(2) for EVERY i')
print('  -- then (C,theta) ordered lexicographically is a scalar latent in which every p_i is')
print('  nondecreasing, coordinates stay conditionally independent, so the mixture IS associated.')
random.seed(20261210)
viol = 0; tested = 0; worst = None
for _ in range(200000):
    k = 3
    # non-crossing: draw a split level per item, class1 below it, class2 above it
    lo = [random.random() for _ in range(k)]
    hi = [lo[i] + (1-lo[i])*random.random() for i in range(k)]
    w = random.random()
    c = [(F(0), None)]
    EXl = [w*lo[i] + (1-w)*hi[i] for i in range(k)]
    Eal = w*lo[0]*lo[1]*lo[2] + (1-w)*hi[0]*hi[1]*hi[2]
    tested += 1
    bad = False
    for i,j in itertools.combinations(range(k),2):
        e = w*lo[i]*lo[j] + (1-w)*hi[i]*hi[j]
        if e - EXl[i]*EXl[j] < -1e-12: bad = True
    r = Eal/(EXl[0]*EXl[1]*EXl[2])
    if r < 1-1e-12: bad = True
    if bad:
        viol += 1
        if worst is None: worst = (lo,hi,w,r)
print('  non-crossing two-class mixtures tested: %d   association violations: %d' % (tested, viol))
if worst: print('  first violation:', worst)

print()
print('='*74)
print('(c)  THE DIMENSION ARGUMENT -- replaces the 712 grid hits')
print('='*74)
print('  For a 1-D latent with p_i(Theta) = Theta and k items, writing m_r = E[Theta^r]:')
print('     phibar  =  (m_2 - m_1^2) / (m_1 - m_1^2)      [reads m_1, m_2 ONLY]')
print('     rho_k   =  m_k / m_1^k                        [reads m_1, m_k ONLY]')
print('  So phibar and rho_3 read DIFFERENT moments.  Fixing {E Theta, Var Theta} fixes (m_1,m_2)')
print('  hence phibar; m_3 is then free in a NONDEGENERATE interval (Hausdorff moment problem on')
print('  [0,1]: for (m_1,m_2) interior to the moment cone the m_3-section of M_3 is a segment of')
print('  positive length, endpoints attained by principal representations).  Codimension exactly')
print('  2, as she guessed -- and the free direction is identified as m_3.')
print()
def mom(supp):   # supp = [(weight, atom)]
    return [sum(w*a**r for w,a in supp) for r in (1,2,3)]
D3 = [(F(1,4),F(0)), (F(1,2),F(1,2)), (F(1,4),F(1))]
D4 = [(F(1,3),F(0)), (F(2,3),F(3,4))]
D5 = [(F(7,20),F(0)), (F(13,20),F(10,13))]
for nm,D in (('D3',D3),('D4',D4),('D5',D5)):
    m1,m2,m3 = mom(D)
    pb = (m2-m1**2)/(m1-m1**2)
    r3 = m3/m1**3
    print('  %s: m1=%-8s m2=%-10s m3=%-10s  phibar=%-8s rho_3=%-10s (%.6f)'
          % (nm,m1,m2,m3,pb,r3,float(r3)))
print()
print('  D3 vs D4 share m1 AND m2 exactly (1/2, 3/8) => SAME phibar = 1/2,')
print('  and differ in m3 (5/16 vs 9/32) => rho_3 = 5/2 vs 9/4.  Exactly the proposition.')
print('  D5 has a different m2 (5/13) so a different phibar (7/13); rho_3 = 400/169 --')
print('  the two quantities Lyra hand-verified both drop out of the moment formulae.')
print()
# nondegeneracy of the m_3 interval at the witness point, by LP over finite support
m1t, m2t = F(1,2), F(3,8)
grid = [F(i,60) for i in range(61)]
best_lo, best_hi = None, None
try:
    from scipy.optimize import linprog
    import numpy as np
    A = np.array([[1.0]*len(grid), [float(a) for a in grid], [float(a*a) for a in grid]])
    b = np.array([1.0, float(m1t), float(m2t)])
    c3 = np.array([float(a**3) for a in grid])
    r1 = linprog(c3, A_eq=A, b_eq=b, bounds=[(0,None)]*len(grid))
    r2 = linprog(-c3, A_eq=A, b_eq=b, bounds=[(0,None)]*len(grid))
    if r1.success and r2.success:
        best_lo, best_hi = r1.fun, -r2.fun
except Exception as e:
    print('  (scipy unavailable: %s)' % e)
if best_lo is not None:
    print('  LP over a 61-atom grid at (m1,m2) = (1/2, 3/8):')
    print('    achievable m_3 in [%.6f, %.6f], length %.6f  => rho_3 in [%.6f, %.6f]'
          % (best_lo, best_hi, best_hi-best_lo, best_lo/0.125, best_hi/0.125))
    print('    NONDEGENERATE, and it contains both witnesses (5/16=%.6f, 9/32=%.6f).'
          % (5/16, 9/32))
