"""Fast version: left-monoid closure via generators."""
import sys
from collections import defaultdict, deque
sys.path.insert(0,'/home/clio/projects/reviews/code-2026-12-09-h1eq')
from hecke import perms, des_right, des_left, dem_prod, longest_parabolic, lmul_s, length
def run(N):
    PN=perms(N); print(f"\n### N={N} ###")
    def dleft(v,j):           # s_j * v
        w=lmul_s(v,j); return w if length(w)>length(v) else v
    closure={}
    for v in PN:                      # S_N * v  via BFS
        seen={v}; dq=deque([v])
        while dq:
            x=dq.popleft()
            for j in range(1,N):
                y=dleft(x,j)
                if y not in seen: seen.add(y); dq.append(y)
        closure[v]=seen
    for i in range(2,N-1):
        J0={i-1,i+1}; wJ0=longest_parabolic(J0,N)
        g0=[g for g in PN if des_right(g,N)=={i} and des_left(g,N)==J0][0]
        star={v:dem_prod(v,g0,N) for v in PN}
        high={v for v in PN if len(des_right(star[v],N))>=2}
        G=[g for g in PN if des_right(g,N)>=J0]
        V={g for g in G if len(des_left(g,N))>=2}
        exch=[g for g in G if g not in V and g in high]
        if not exch: print(f" i={i}: no excluded-high g"); continue
        for g in exch:
            cands=[(u2,dem_prod(u2,wJ0,N)) for u2 in PN
                   if u2!=g and g in closure[u2] and u2 in high
                   and dem_prod(u2,wJ0,N) in V]
            print(f" i={i}: g={g}  usable left-factorisations: {len(cands)}  e.g. {cands[:2]}")
if __name__=='__main__':
    for N in eval(sys.argv[1]): run(N)
