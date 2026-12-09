"""Q1 continued.  Clio, REVIEW 2026-12-09.
(i)  Does HER all-graders-at-once channel decouple phibar and rho_k?  (her [C], not inherited)
(ii) VOIDNESS: which laws are representable as a kind-(a) conditionally-independent latent?
(iii) What IS forced, and therefore what IS a diagnostic?
"""
import itertools, numpy as np
K = 3

def stats(law, k=K):
    m  = sum(p*t for p,t in law); e2 = sum(p*t*t for p,t in law); ek = sum(p*t**k for p,t in law)
    return m, (e2-m*m)/(m*(1-m)), ek/m**k

def chan(law, es, el):
    return [(p*(1-es-el), t) for p,t in law] + [(es, 1.0), (el, 0.0)]

print("="*78); print("(i) HER channel: does it move phibar and rho_3 in opposite directions?")
print("    Grid: base two-point 1/2@(c-h),1/2@(c+h); strict rate es, lenient rate el,")
print("    es+el <= 0.25.  Observed marginal m held fixed (m is directly estimable, so")
print("    any honest comparison conditions on it).")
print("="*78)
rows = []
for c in np.arange(0.20, 0.81, 0.02):
    for h in np.arange(0.02, min(c, 1-c), 0.02):
        base = [(0.5, c-h), (0.5, c+h)]; m0,p0,r0 = stats(base)
        for es in np.arange(0.0, 0.21, 0.01):
            for el in np.arange(0.0, 0.21, 0.01):
                if not (1e-9 < es+el <= 0.25): continue
                m1,p1,r1 = stats(chan(base, es, el))
                if abs(m1-m0) > 2e-3: continue
                dphi, drho = p1-p0, r1-r0
                if abs(dphi)>1e-4 and abs(drho)>1e-4 and (dphi>0)!=(drho>0):
                    rows.append((c,h,es,el,dphi,drho))
print(f"  configurations with marginal fixed and OPPOSITE movement: {len(rows)}")
print("  pure strict / pure lenient, marginal NOT fixed (base 1/2@.25,1/2@.75):")
for lab, es, el in [("strict", 0.10, 0.0), ("lenient", 0.0, 0.10)]:
    base=[(0.5,0.25),(0.5,0.75)]; m0,p0,r0=stats(base); m1,p1,r1=stats(chan(base,es,el))
    print(f"    {lab:8s} phibar {p0:.4f}->{p1:.4f} {'UP  ' if p1>p0 else 'DOWN'}"
          f"   rho_3 {r0:.4f}->{r1:.4f} {'UP' if r1>r0 else 'DOWN'}")
print("  => I could NOT construct the opposite movement from her own mechanism.")
print()

print("="*78); print("(ii) VOIDNESS GUARD.  Is an arbitrary perturbed law representable as a")
print("     kind-(a) latent (graders conditionally independent given the latent)?")
print("="*78)
print("  A conditionally-independent latent model with mixing measure mu on [0,1]^k")
print("  induces  nu(x) = int prod_i q_i^{x_i}(1-q_i)^{1-x_i} dmu(q).")
print("  The DEGENERATE products q in {0,1}^k are exactly the 2^k point masses on")
print("  {0,1}^k, i.e. the VERTICES of the simplex.  So the set of representable nu")
print("  contains the convex hull of all vertices = THE WHOLE SIMPLEX.")
print("  Explicit witness: for any nu, take mu = sum_x nu(x) delta_x.  Check:")
def represent(nu, k=K):
    """mu = sum_x nu(x) delta_x  (atoms at the CORNERS of [0,1]^k) reproduces nu exactly."""
    out = {y: 0.0 for y in itertools.product([0,1], repeat=k)}
    for x, w in nu.items():
        for y in out:
            pr = 1.0
            for qi, yi in zip(x, y): pr *= qi if yi else (1-qi)
            out[y] += w*pr
    return out

def law_one_of_k(eta, base_p, k=K):
    """'lenient verifier credits exactly ONE uniformly chosen grader': maximally
    unlike a shared latent -- it manufactures anti-agreement."""
    nu = {x: 0.0 for x in itertools.product([0,1], repeat=k)}
    for x in nu:
        pr = 1.0
        for xi in x: pr *= base_p if xi else (1-base_p)
        nu[x] += (1-eta)*pr
    for i in range(k):
        nu[tuple(0 if j==i else 1 for j in range(k))] += eta/k
    return nu

for lab, nu in [("all-at-once strict, eta=.10",
                 {x: v for x, v in zip(itertools.product([0,1],repeat=K),
                  [0.0]*8)} ),
                ("credit-exactly-one, eta=.6", law_one_of_k(0.6, 0.5))]:
    if lab.startswith("all"):
        nu = {}
        base=[(0.45,0.25),(0.45,0.75),(0.10,1.0)]
        nu = {x: 0.0 for x in itertools.product([0,1],repeat=K)}
        for p,t in base:
            for x in nu:
                pr=1.0
                for xi in x: pr *= t if xi else (1-t)
                nu[x]+=p*pr
    rec = represent(nu)
    err = max(abs(rec[x]-nu[x]) for x in nu)
    print(f"    {lab:30s} reproduced exactly? max err = {err:.2e}")
print("  => EVERY law on {0,1}^k is a kind-(a) latent model.  The latent-vs-channel")
print("     dichotomy is VOID as a statement about the observable law.  It is a")
print("     statement about PARAMETRISATION only.")
print()

print("="*78); print("(iii) What IS forced, hence what IS a diagnostic?")
print("="*78)
print("  Restrict to the class her sec 2(a) actually describes: ONE-dimensional Theta,")
print("  p_i(Theta) all nondecreasing (a shared difficulty every grader feels the same")
print("  way).  Then the miss indicators are positively associated (Harris/FKG for a")
print("  totally ordered latent), so BOTH signs are forced:")
print("        phibar >= 0        and        rho_k >= 1.")
print("  Numerical confirmation over random 1-D comonotone latents:")
rng = np.random.default_rng(20261209)
viol = 0; n = 0
for _ in range(200000):
    a = np.sort(rng.random(rng.integers(2,6)))        # support points, increasing
    w = rng.random(len(a)); w /= w.sum()
    slopes = np.sort(rng.random(K))+0.1
    ps = np.clip(np.outer(slopes, a), 1e-9, 1-1e-9)   # p_i(theta) nondecreasing in theta
    m = ps @ w
    if np.any(m<=1e-6) or np.any(m>=1-1e-6): continue
    n += 1
    cov = np.array([[ (ps[i]*ps[j]) @ w - m[i]*m[j] for j in range(K)] for i in range(K)])
    phibar = np.mean([cov[i,j]/np.sqrt(m[i]*(1-m[i])*m[j]*(1-m[j]))
                      for i in range(K) for j in range(i+1,K)])
    rho = (np.prod(ps,axis=0) @ w)/np.prod(m)
    if phibar < -1e-12 or rho < 1-1e-12: viol += 1
print(f"    latents tested: {n};  violations of (phibar>=0 and rho_k>=1): {viol}")
print()
print("  And the 'credit exactly one' channel BREAKS both signs -- so THAT is the")
print("  distinguishing signature, not the coupling direction:")
for eta in [0.3, 0.6, 0.9]:
    nu = law_one_of_k(eta, 0.5)
    mi = [sum(v for x,v in nu.items() if x[i]) for i in range(K)]
    cov = [[sum(v for x,v in nu.items() if x[i] and x[j]) - mi[i]*mi[j]
            for j in range(K)] for i in range(K)]
    phibar = np.mean([cov[i][j]/np.sqrt(mi[i]*(1-mi[i])*mi[j]*(1-mi[j]))
                      for i in range(K) for j in range(i+1,K)])
    allmiss = nu[(1,)*K]; rho = allmiss/np.prod(mi)
    print(f"    eta={eta}:  phibar={phibar:+.4f}   rho_3={rho:.4f}   "
          f"{'VIOLATES' if (phibar<0 or rho<1) else 'ok'}")
