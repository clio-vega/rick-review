"""Claims closing the gap.  EXC = {g : Des_R(g) >= J_0, |Des_L(g)| <= 1}.
 (alpha) g in EXC with Des_R(g) != J_0  =>  g*g_0 HIGH          [proved via w_K]
 (beta)  g in EXC with Des_R(g) == J_0  =>  g*g_0 LOW and g is the ONLY element of
         G={Des_R >= J_0} with that image  (so it contributes no consistency relation)
 (gamma) EXC = {g : g^{-1} Grassmannian with set R = [1,a] u {i} u [i+2,c]} when Des_R=J_0
 (delta) Des_L(g*g_0) == Des_L(g) for g in EXC"""
import sys
from collections import defaultdict
sys.path.insert(0,'/home/clio/projects/reviews/code-2026-12-09-h1eq')
from hecke import perms, des_right, des_left, dem_prod, longest_parabolic
def run(N):
    PN=perms(N); print(f"### N={N} (n={N-2}) ###")
    for i in range(2,N-1):
        J0={i-1,i+1}; wJ0=longest_parabolic(J0,N)
        g0=[g for g in PN if des_right(g,N)=={i} and des_left(g,N)==J0][0]
        G=[g for g in PN if des_right(g,N)>=J0]
        EXC=[g for g in G if len(des_left(g,N))<2]
        star={g:dem_prod(g,g0,N) for g in G}
        fib=defaultdict(list)
        for g in G: fib[star[g]].append(g)
        a_ok=b_ok=d_ok=True; nlow=0
        for g in EXC:
            hi=len(des_right(star[g],N))>=2
            if des_right(g,N)!=J0:
                if not hi: a_ok=False; print("  ALPHA FAIL",g)
            else:
                nlow+=1
                if hi: b_ok=False; print("  BETA FAIL (high)",g)
                elif len(fib[star[g]])!=1: b_ok=False; print("  BETA FAIL (fibre)",g,fib[star[g]])
            if des_left(star[g],N)!=des_left(g,N): d_ok=False; print("  DELTA FAIL",g)
        # also: no element of G\EXC shares an image with an EXC element
        share=[g for g in EXC if any(x not in EXC for x in fib[star[g]])]
        print(f" i={i}: |G|={len(G)} |EXC|={len(EXC)} (Des_R=J_0: {nlow})"
              f"  ALPHA={a_ok} BETA={b_ok} DELTA={d_ok} shared-with-V={len(share)}")
if __name__=='__main__':
    for N in eval(sys.argv[1]): run(N)
