"""The Corollary leans on switching being an involution: Sigma_lam o Sigma_mu = id.
Checked independently here (the remaining input, C^2 = id, is not tested)."""
import fresh as F
from census import triples
tot = inv = 0
for (lam, mu, nu) in triples(7, 4):
    if not lam or not mu: continue
    for b in F.hypothesis_set(lam, mu, nu, 4):
        tot += 1
        T = F.beta_CM(b, lam, mu, nu)
        S = F.Sigma(T, mu)[0]                 # in LR(nu/lam; mu)
        back = F.Sigma(S, lam)[0]             # switch back against Can(lam)
        if back == T: inv += 1
print("Sigma_lam o Sigma_mu o beta_CM == beta_CM:  %d/%d" % (inv, tot))
