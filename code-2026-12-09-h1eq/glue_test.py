"""(G) glue exactness at level r is an n-FREE statement:
   dim G_r  ?=  N! - #{w in S_N : |[N-1] \ Des_L(w)| < r}
(the right side is dim A|_{T>=r}, assuming ann_H(K_J)=pibar_{w_J}H, itself tested at r=1,2.)
"""
import itertools, sys
from collections import defaultdict
from hecke import perms, des_left, dem_prod, longest_parabolic
from reduce import rank_mod

def glue_dim(N,r):
    PN=perms(N)
    Js=[frozenset(J) for J in itertools.combinations(range(1,N),r)]
    X={J:[w for w in PN if J<=des_left(w,N)] for J in Js}
    var={}
    for J in Js:
        for u in X[J]: var[(J,u)]=len(var)
    wcache={}
    rows=[]
    for i,J in enumerate(Js):
        for J2 in Js[i+1:]:
            U=J|J2
            if U not in wcache: wcache[U]=longest_parabolic(U,N)
            wU=wcache[U]
            acc=defaultdict(dict)
            for u in X[J]:
                t=dem_prod(wU,u,N); acc[t][var[(J,u)]]=acc[t].get(var[(J,u)],0)+1
            for u in X[J2]:
                t=dem_prod(wU,u,N); acc[t][var[(J2,u)]]=acc[t].get(var[(J2,u)],0)-1
            for t,rr in acc.items():
                rr={c:v for c,v in rr.items() if v}
                if rr: rows.append(rr)
    return len(var)-rank_mod(rows), len(var)

def predicted(N,r):
    PN=perms(N); import math
    return math.factorial(N)-sum(1 for w in PN if len([i for i in range(1,N) if i not in des_left(w,N)])<r)

if __name__=='__main__':
    for r in (1,2,3):
        for N in range(max(2,r+1),8):
            if N>6 and r>1: continue
            g,nv=glue_dim(N,r); p=predicted(N,r)
            print(f"r={r} N={N}: dim G_r={g} (vars {nv})  predicted A|T>=r={p}  GLUE_EXACT={g==p}",flush=True)
