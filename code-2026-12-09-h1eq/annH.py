"""Projectivity turns ann_H(T) into a computation inside H_N(0):
   v_{u_mu}h=0 <=> pi_{w_{J_mu}}h=0, and {w_J*d : |J|>=r} = {u : |Des_L(u)|>=r}, so
      ann_H(T) = { g : pi_u g = 0 for every u with |Des_L(u)| >= r }.
   Hence dim A depends only on (N,r).  Cross-checked against the word-basis rank."""
import itertools, math
from collections import defaultdict
from hecke import perms, des_left, dem_prod
from reduce import rank_mod, ann_dims

def ann_dim_inH(N,r):
    PN=perms(N); idx={w:k for k,w in enumerate(PN)}
    rows=[]
    for u in PN:
        if len(des_left(u,N))<r: continue
        acc=defaultdict(dict)
        for w in PN:
            t=dem_prod(u,w,N); acc[t][idx[w]]=acc[t].get(idx[w],0)+1
        rows.extend(acc.values())
    return len(PN)-rank_mod(rows)

if __name__=='__main__':
    for (n,N) in [(2,3),(3,4),(2,4),(3,5),(4,5),(2,5)]:
        r=N-n
        a=ann_dim_inH(N,r); w=ann_dims(n,N,r)['ann_T']
        print(f"(n,N)=({n},{N}) r={r}: ann_H(T) in H = {a}   on words = {w}   MATCH={a==w}",flush=True)
    for N in range(2,8):
        print('N=%d  dim ann_H(T) by r:'%N,
              {r:ann_dim_inH(N,r) for r in range(1,min(N,4))},flush=True)
