"""For each EXCLUDED HIGH g (Des_R(g)>=J_0, |Des_L(g)|<=1, g*g_0 high), search for a
certificate placing pi_g in calL:
   g_1,g_2 in V with g_1*g_0 = g_2*g_0 (low), and u with u*g_1 = g and u*g_2 in V-high.
Then pi_g = pi_u(pi_{g1}-pi_{g2}) + pi_{u*g2}  in calL."""
import sys
from collections import defaultdict
sys.path.insert(0,'/home/clio/projects/reviews/code-2026-12-09-h1eq')
from hecke import perms, des_right, des_left, dem_prod, longest_parabolic
def run(N):
    PN=perms(N); print(f"\n### N={N} ###")
    for i in range(2,N-1):
        J0={i-1,i+1}
        g0=[g for g in PN if des_right(g,N)=={i} and des_left(g,N)==J0][0]
        star={v:dem_prod(v,g0,N) for v in PN}
        high={v for v in PN if len(des_right(star[v],N))>=2}
        G=[g for g in PN if des_right(g,N)>=J0]
        V={g for g in G if len(des_left(g,N))>=2}
        exch=[g for g in G if g not in V and g in high]
        if not exch: print(f" i={i}: no excluded-high g"); continue
        byimg=defaultdict(list)
        for g in V:
            if g not in high: byimg[star[g]].append(g)
        pairs=[(a,b) for cls in byimg.values() for a in cls for b in cls if a!=b]
        for g in exch:
            found=None
            for (g1,g2) in pairs:
                for u in PN:
                    if dem_prod(u,g1,N)==g:
                        t=dem_prod(u,g2,N)
                        if t in V and t in high: found=(u,g1,g2,t); break
                if found: break
            print(f" i={i}: g={g} -> certificate {'FOUND' if found else 'NOT FOUND'} {found}")
if __name__=='__main__':
    for N in eval(sys.argv[1]): run(N)
