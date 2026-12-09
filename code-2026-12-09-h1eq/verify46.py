"""(a) dim A and dim ann_H(T), dim ann_H(T>=r) computed DIRECTLY on words at (4,6) and (3,6);
   (b) M_mu is projective:  M_mu ~ pi_{w_J} H  as right H-modules."""
import sys, itertools, math
sys.path.insert(0,'/home/clio/projects/reviews/code-2026-11-14-q77')
from core import move, words_of_weight, compositions
from hecke import perms, des_left, longest_parabolic, rmul_s, des_right, length
from reduce import rank_mod, Dset, pi_u_word

def direct(n,N,r):
    words=list(itertools.product(range(1,n+1),repeat=N)); W=len(words)
    widx={w:k for k,w in enumerate(words)}
    hi=[x for x in words if len(Dset(x))>=r]
    PN=perms(N)
    rows=[{widx[x]*W+widx[pi_u_word(x,u,N)]:1 for x in words} for u in PN]
    dA=rank_mod(rows)
    rows=[{widx[x]*W+widx[pi_u_word(x,u,N)]:1 for x in hi} for u in PN]
    dAhi=rank_mod(rows)
    return dA, len(PN)-dA, dAhi, len(PN)-dAhi

def proj_check(n,N):
    """M_mu = v_{u_mu} H  vs  pi_{w_J} H : the surjection pi_{w_J}h -> v_{u_mu}h is well defined
       and dimensions agree => iso.  Verify dims and the pi_{w_J}-invariance of the generator."""
    ok=True
    PN=perms(N)
    for mu in compositions(N,n):
        J=frozenset(i for i in range(1,N) if True)  # recompute J_mu
        # J_mu = positions interior to a constant block of u_mu
        u0=tuple(c for c,k in enumerate(mu,1) for _ in range(k))
        J=frozenset(i for i in range(1,N) if u0[i-1]==u0[i])
        dimM=len(words_of_weight(mu))
        dimP=sum(1 for w in PN if J<=des_left(w,N))
        wJ=longest_parabolic(J,N) if J else tuple(range(1,N+1))
        inv = (pi_u_word(u0,wJ,N)==u0)          # v_{u_mu} . pi_{w_J} = v_{u_mu}
        if not (dimM==dimP and inv): ok=False; print('  FAIL',mu,dimM,dimP,inv)
    return ok

if __name__=='__main__':
    for (n,N) in [(2,3),(3,4),(2,4),(3,5),(4,5),(2,5)]:
        print((n,N),'M_mu ~ pi_{w_J}H for every weight:',proj_check(n,N),flush=True)
    for (n,N) in [(4,6),(3,6)]:
        r=N-n
        dA,annT,dAhi,annhi=direct(n,N,r)
        print(f"(n,N)=({n},{N}) r={r}: DIRECT dim A={dA} ann(T)={annT} "
              f"A|T>=r={dAhi} ann(T>=r)={annhi}",flush=True)
