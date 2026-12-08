from clio_prove302 import *
from itertools import permutations
# Conjecture 2: for aux mu,  a_{n,m}.1_mu = +/- pibar_{u'_mu}.1_mu  for SOME u'_mu in S_N.
# Brute force over all u' in S_N where N <= 6. Use the lesioned (y not in H) aux weights.
print("Conjecture 2 brute-force search over ALL u' in S_N (N<=6):")
print(f"{'(n,m)':>7} {'y':>2} {'N':>2} {'|S_N|':>5} {'#u with pibar_u = +a':>20} {'= -a':>6} {'verdict':>9}")
for (n,m) in [(3,2),(3,3),(4,2)]:
    N=n+m
    if N>6: continue
    fa=a_factors(n,m); Hs=H_set(n,m)
    for y in range(1,n-m+2):
        mu=wt(tuple(range(1,n+1))+(y,)+Hs,n)
        blk=msperms(mu)
        aval={v:apply_word({v:1},fa) for v in blk}
        plus=[];minus=[]
        for u in permutations(range(N)):
            # pibar_u via a reduced word of u (bubble sort)
            p=list(u); sw=[]
            while True:
                done=True
                for i in range(N-1):
                    if p[i]>p[i+1]:
                        p[i],p[i+1]=p[i+1],p[i]; sw.append(i+1); done=False; break
                if done: break
            wd=[(i,1) for i in reversed(sw)]
            okp=True; okm=True
            for v in blk:
                r=apply_word({v:1},wd)
                if okp and addvec(aval[v],r,-1): okp=False
                if okm and addvec(aval[v],r,+1): okm=False
                if not okp and not okm: break
            if okp: plus.append(u)
            if okm: minus.append(u)
        vd = "FOUND" if (plus or minus) else "NO u' EXISTS"
        print(f"{str((n,m)):>7} {y:>2} {N:>2} {len(list(permutations(range(N)))):>5} {len(plus):>20} {len(minus):>6} {vd:>9}")
        if plus: print(f"         u' with pibar_u' = +a : {plus[:3]}")
        if minus: print(f"         u' with pibar_u' = -a : {minus[:3]}")
