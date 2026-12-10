"""Better mechanism: pi_g = pi_{u'} pi_{u''} with g = u' * u''.  If pi_{u''} chat = 0 is an
AVAILABLE constraint (u''*g_0 high and u''*w_{J0} in V) then pi_g chat = 0 follows."""
import sys
from collections import defaultdict
sys.path.insert(0,'/home/clio/projects/reviews/code-2026-12-09-h1eq')
from hecke import perms, des_right, des_left, dem_prod, longest_parabolic
def run(N):
    PN=perms(N); print(f"\n### N={N} ###")
    for i in range(2,N-1):
        J0={i-1,i+1}; wJ0=longest_parabolic(J0,N)
        g0=[g for g in PN if des_right(g,N)=={i} and des_left(g,N)==J0][0]
        star={v:dem_prod(v,g0,N) for v in PN}
        high={v for v in PN if len(des_right(star[v],N))>=2}
        G=[g for g in PN if des_right(g,N)>=J0]
        V={g for g in G if len(des_left(g,N))>=2}
        exch=[g for g in G if g not in V and g in high]
        if not exch: print(f" i={i}: no excluded-high g"); continue
        # left-multiples:  reach[u''] = {u'*u''}
        for g in exch:
            cands=[]
            for u2 in PN:
                if u2==g: continue
                if any(dem_prod(u1,u2,N)==g for u1 in PN):
                    if u2 in high:
                        t=dem_prod(u2,wJ0,N)
                        if t in V: cands.append((u2,t))
            print(f" i={i}: g={g}  usable left-factorisations: {len(cands)}  e.g. {cands[:2]}")
if __name__=='__main__':
    for N in eval(sys.argv[1]): run(N)
