"""Clio's own check of the per-pair lambda cap (written BEFORE reading Lyra 83f6017).

S = X_a + X_b = (W_i(a)-W_i(b)) (W_j(a)-W_j(b)) - 2 delta.
Claim: min S = -(1+2delta), attained at (W_i(a),W_i(b),W_j(a),W_j(b)) = (1,0,0,1) or (0,1,1,0),
so 1+lam*S >= 0  <=>  lam <= 1/(1+2 delta) (tight when that atom has positive mass).
Per-item minima X_a = X_b = -(1+delta) cannot co-occur (need W_j(b)=1 and W_j(b)=0).
Also: E[S | theta] = dp_i dq - 2 delta with |dp|,|dq| <= 2 eps, delta = 2 eps^2  =>  <= 0,
with equality when both slopes equal L (Lyra's DGP: both slopes 1/2 = L).
"""
import itertools, numpy as np
def judge(theta):
    return 0.30+0.50*(theta-0.5), 0.35+0.50*(theta-0.5)
delta = 0.0  # range check is delta-independent apart from the shift
vals = {}
for w in itertools.product((0,1), repeat=4):
    wia, wib, wja, wjb = w
    xa = wia*wja - wia*wjb; xb = wib*wjb - wib*wja
    vals[w] = (xa, xb, xa+xb, (wia-wib)*(wja-wjb))
assert all(v[2] == v[3] for v in vals.values()), "pair-sum factorisation"
print("min X_a+X_b (delta=0):", min(v[2] for v in vals.values()),
      "attained at", [w for w,v in vals.items() if v[2] == -1])
print("joint (X_a,X_b) = (-1,-1) occurs:", any(v[0] == -1 and v[1] == -1 for v in vals.values()))
# exact means in Lyra's DGP, eps from theta with L = 1/2
L = 0.5; worst = -9; mins = []
for ta, tb in [(0.5-1/42, 0.5+1/42), (0.1, 0.3), (0.0, 1.0), (0.45, 0.47)]:
    (pa, qa), (pb, qb) = judge(ta), judge(tb)
    eps = L*abs(ta-tb)/2; d = 2*eps**2
    ES = (pa-pb)*(qa-qb) - 2*d
    patom = pa*(1-pb)*(1-qa)*qb + (1-pa)*pb*qa*(1-qb)
    lam = 1/(1+2*d)
    Emin = 1 + lam*(-1-2*d)
    print(f"theta=({ta:.3f},{tb:.3f}) delta={d:.3e} E[S]={ES:+.2e} P(min atom)={patom:.3e} 1+lam*min={Emin:+.1e}")
    worst = max(worst, ES)
print("max E[S] over cases:", worst)
# random Lipschitz-L marginals: E[S] <= 0 whenever |dp|,|dq| <= L|dtheta|
rng = np.random.default_rng(1); mx = -9
for _ in range(200000):
    dth = rng.uniform(0, 1); dp, dq = rng.uniform(-L*dth, L*dth, 2)
    mx = max(mx, dp*dq - 2*2*(L*dth/2)**2)
print("random (A_L) scan, max E[S]:", f"{mx:+.3e}")
