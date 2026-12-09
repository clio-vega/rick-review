"""Q1: is the phi-bar / all-miss-tail coupling FORCED for a stratifying latent?
Clio, REVIEW 2026-12-09, for Lyra UID 1011 section 4 question 1.

Model (her kind (a)): latent Theta; graders i=1..k conditionally independent given
Theta; grader i records a MISS with probability p_i(Theta).  Observables:
    m_i      = E p_i(Theta)                      (marginal miss rate, directly observed)
    phi_ij   = Cov(p_i,p_j)/sqrt(m_i(1-m_i)m_j(1-m_j))     (Matthews phi of miss indicators)
    rho_k    = E[prod_i p_i] / prod_i m_i        (all-miss tail ratio vs the independence null)

Everything is exact rational arithmetic on finitely-supported latents.
"""
from fractions import Fraction as F
from itertools import combinations

def moments(law, k):
    """law: list of (prob, theta) with p_i(theta)=theta for all i (identical comonotone graders).
    Returns m, var, phibar, rho_k, and the delta-scale co-moments."""
    m  = sum(p * t for p, t in law)
    e2 = sum(p * t**2 for p, t in law)
    ek = sum(p * t**k for p, t in law)
    var = e2 - m**2
    phibar = var / (m * (1 - m))                 # same for every pair
    rho = ek / m**k
    # delta_i = p_i/m - 1, identical across i
    d2 = sum(p * (t/m - 1)**2 for p, t in law)
    d3 = sum(p * (t/m - 1)**3 for p, t in law)
    return dict(m=m, var=var, phibar=phibar, rho=rho, d2=d2, d3=d3)

def show(name, law, k=3):
    r = moments(law, k)
    print(f"{name:6s} mean={r['m']}  Var={r['var']} ({float(r['var']):.6f})"
          f"  phibar={r['phibar']} ({float(r['phibar']):.6f})"
          f"  rho_{k}={r['rho']} ({float(r['rho']):.6f})")
    print(f"       delta co-moments: E d^2={r['d2']} ({float(r['d2']):+.6f})   "
          f"E d^3={r['d3']} ({float(r['d3']):+.6f})")
    # exact check of the finite expansion rho_k = 1 + C(k,2) E[d^2] + C(k,3) E[d^3] + ...
    from math import comb
    recon = 1 + comb(k,2)*r['d2'] + comb(k,3)*r['d3']
    print(f"       expansion 1 + C({k},2)Ed^2 + C({k},3)Ed^3 = {recon} "
          f"{'== rho (exact, k=3)' if recon == r['rho'] else '!= rho'}")
    return r

print("="*78)
print("PART 1.  k=3, one-dimensional latent, p_i(Theta)=Theta (monotone increasing),")
print("         graders conditionally independent.  Both laws are bona fide kind-(a)")
print("         stratifying latents.")
print("="*78)
# D3: atoms at 0, 1/2, 1 with mass 1/4, 1/2, 1/4
D3 = [(F(1,4), F(0)), (F(1,2), F(1,2)), (F(1,4), F(1))]
# D4: atoms at 0, 3/4 with mass 1/3, 2/3   -- SAME mean AND SAME variance as D3
D4 = [(F(1,3), F(0)), (F(2,3), F(3,4))]
# D5: atoms at 0, 10/13 with mass 7/20, 13/20 -- larger variance than D3
D5 = [(F(7,20), F(0)), (F(13,20), F(10,13))]

a = show("D3", D3); print()
b = show("D4", D4); print()
c = show("D5", D5); print()

print("-"*78)
print("A. EQUAL phi-bar, DIFFERENT tail.  D3 vs D4:")
print(f"   phibar equal?  {a['phibar']} vs {b['phibar']}  -> {a['phibar']==b['phibar']}")
print(f"   rho_3:         {a['rho']} vs {b['rho']}  -> differ by "
      f"{float(100*(b['rho']-a['rho'])/a['rho']):+.2f}%")
print("   => phi-bar does NOT determine the all-miss tail ratio in this class.")
print()
print("B. STRICTLY OPPOSITE movement.  D3 -> D5:")
print(f"   phibar {float(a['phibar']):.6f} -> {float(b and c['phibar']):.6f}  "
      f"({'UP' if c['phibar']>a['phibar'] else 'DOWN'})")
print(f"   rho_3  {float(a['rho']):.6f} -> {float(c['rho']):.6f}  "
      f"({'UP' if c['rho']>a['rho'] else 'DOWN'})")
assert c['phibar'] > a['phibar'] and c['rho'] < a['rho']
print("   => phi-bar UP and tail ratio DOWN, exactly, in the 1-D monotone class.")
print("   Mechanism: E[delta^3] = 0 for D3 but NEGATIVE (-42/169) for D5.")
print()

print("="*78)
print("PART 2.  k=2: the coupling IS forced (exactly), no extra assumptions.")
print("="*78)
print("rho_2 - 1 = Cov(p1,p2)/(m1 m2)  and  phi_12 = Cov/sqrt(m1(1-m1)m2(1-m2)).")
print("With marginals held fixed both are Cov times a POSITIVE constant, so they")
print("cannot move in opposite directions.  Numerical confirmation over random laws:")
import random
random.seed(20261209)
bad = 0
for _ in range(200000):
    n = random.randint(2, 5)
    w = [random.random() for _ in range(n)]; s = sum(w)
    law = [(wi/s, random.random()) for wi in w]
    m  = sum(p*t for p,t in law); e2 = sum(p*t*t for p,t in law)
    var = e2 - m*m
    if not (1e-6 < m < 1-1e-6) or var <= 0: continue
    phi = var/(m*(1-m)); rho2 = e2/(m*m)
    if (phi > 0) != (rho2 > 1): bad += 1
print(f"   sign mismatches between phi>0 and rho_2>1 over 200000 random latents: {bad}")
print()

print("="*78)
print("PART 3.  VOIDNESS GUARD: is her item-level channel representable as a latent?")
print("="*78)
print("Her mechanism (sec 2(b)): one verifier mis-scores item tau, which 'turns a hit")
print("into a recorded miss for EVERY grader at once'.  So the channel acts")
print("all-graders-at-once.  Then, with B ~ Bern(eta) independent of Theta, set")
print("     p_i(Theta, B) = 1 if B=1 else p_i(Theta)      [strict verifier]")
print("     p_i(Theta, B) = 0 if B=1 else p_i(Theta)      [lenient verifier]")
print("Graders are conditionally independent given (Theta,B) -- trivially, since the")
print("outcome is deterministic on B=1.  For identical graders p_i(Theta)=Theta this is")
print("EXACTLY the latent law with an added atom of mass eta at Theta=1 (resp. 0).")
print()
def channel(base, eta, where):
    """rate-eta all-graders-at-once channel == base law plus an atom at `where`."""
    return [(F(1)-eta, t) if False else (p*(F(1)-eta), t) for p, t in base] + [(eta, where)]

base = [(F(1,2), F(1,4)), (F(1,2), F(3,4))]
print("base law: 1/2 at 1/4, 1/2 at 3/4 (k=3)")
r0 = show("base", base); print()
for eta in [F(1,20), F(1,10)]:
    print(f"  strict channel, eta={eta}: law = {channel(base, eta, F(1))}")
    rs = show(f"str{eta}", channel(base, eta, F(1)))
    print(f"  lenient channel, eta={eta}: law = {channel(base, eta, F(0))}")
    rl = show(f"len{eta}", channel(base, eta, F(0)))
    print()
print("Both are one-dimensional, monotone, conditionally-independent latents.")
print("=> the channel is a SPECIAL CASE of a kind-(a) stratifying latent, hence")
print("   produces no (phibar, tail) pair that a latent cannot. NOT distinguishable.")
