import fresh as F
from census import triples
from lesions import beta_CM_desc
tot=elig=elig_fail=0
for (lam,mu,nu) in triples(7,4):
    if not lam or not mu: continue
    for b in F.hypothesis_set(lam,mu,nu,4):
        tot+=1
        T=F.beta_CM(b,lam,mu,nu); D=beta_CM_desc(b,lam,mu,nu)
        if T!=D:
            elig+=1
            if F.Sigma(D,mu)[0]!=F.beta_Q(b,lam,mu,nu): elig_fail+=1
print("L1 (bCM rows decreasing): eligible (lesion actually changes bCM) %d/%d; of those it FAILS %d/%d"%(elig,tot,elig_fail,elig))
