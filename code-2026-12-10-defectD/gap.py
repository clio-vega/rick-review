"""Diagnose the excluded g's: Des_R(g) >= J_0 but |Des_L(g)| <= 1."""
import sys, itertools
from collections import defaultdict
sys.path.insert(0,'/home/clio/projects/reviews/code-2026-12-09-h1eq')
from hecke import perms, des_right, des_left, dem_prod, longest_parabolic
def run(N):
    PN=perms(N); print(f"\n### N={N} ###")
    for i in range(2,N-1):
        J0={i-1,i+1}; wJ0=longest_parabolic(J0,N)
        g0=[g for g in PN if des_right(g,N)=={i} and des_left(g,N)==J0][0]
        V={g for g in PN if des_right(g,N)>=J0 and len(des_left(g,N))>=2}
        exc=[g for g in PN if des_right(g,N)>=J0 and len(des_left(g,N))<2]
        byimg=defaultdict(list)
        for g in PN:
            if des_right(g,N)>=J0: byimg[dem_prod(g,g0,N)].append(g)
        print(f" i={i}: g_0={g0}  J_0={sorted(J0)}  |V|={len(V)}  |excluded|={len(exc)}")
        for g in exc:
            im=dem_prod(g,g0,N); hi=len(des_right(im,N))>=2
            sharp=dem_prod(wJ0,g,N)
            cls=byimg[im]; inV=[x for x in cls if x in V]
            print(f"   g={g} Des_L={sorted(des_left(g,N))} Des_R={sorted(des_right(g,N))}"
                  f" | g*g0={im} Des_R(im)={sorted(des_right(im,N))} HIGH={hi}"
                  f" Des_L(im)={sorted(des_left(im,N))}"
                  f" | class size={len(cls)}, in V={len(inV)}"
                  f" | wJ0*g={sharp} (wJ0*g)*g0={dem_prod(sharp,g0,N)} SAME={dem_prod(sharp,g0,N)==im}")
if __name__=='__main__':
    for N in eval(sys.argv[1]): run(N)
