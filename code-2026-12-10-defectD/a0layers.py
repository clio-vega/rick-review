"""A_0 = ann_H(T_{>=r})/ann_H(T), and its projection onto each layer K.
ann_H(span X) computed as kernel of h -> (v_x h)_{x in X} on the pi_u basis."""
import sys, itertools
from collections import defaultdict
sys.path.insert(0,'/home/clio/projects/reviews/code-2026-11-14-q77')
sys.path.insert(0,'/home/clio/projects/reviews/code-2026-12-09-h1eq')
from core import move, words_of_weight, asc, S_of, compositions
from hecke import perms
from reduce import rank_mod, Dset, pi_u_word

def run(n,N):
    r=N-n
    words=list(itertools.product(range(1,n+1),repeat=N))
    widx={w:k for k,w in enumerate(words)}; W=len(words)
    PN=perms(N)
    img={}                                   # u -> dict x->pi_u(x)
    for u in PN: img[u]={x:pi_u_word(x,u,N) for x in words}
    hi=[x for x in words if len(Dset(x))>=r]
    low=[x for x in words if len(Dset(x))<r]
    bylayer=defaultdict(list)
    for x in low: bylayer[Dset(x)].append(x)
    def anndim(X):
        rows=[{widx[x]*W+widx[img[u][x]]:1 for x in X} for u in PN]
        return len(PN)-rank_mod(rows)
    aT  = anndim(words)
    aHi = anndim(hi)
    print(f"\n=== (n,N)=({n},{N}) r={r} ===")
    print(f"  dim ann_H(T)={aT}  dim ann_H(T>=r)={aHi}  => dim A_0={aHi-aT}"
          f"   [2^N-N={2**N-N}, matches ann(T>=r)? {aHi==2**N-N if r==2 else 'n/a'}]")
    tot=0
    for K in sorted(bylayer,key=lambda K:(len(K),sorted(K))):
        aK = anndim(hi+bylayer[K])
        d = aHi-aK; tot+=d
        print(f"    layer D={sorted(K)} ({len(bylayer[K])} words): dim proj_K(A_0) = {d}")
    print(f"  SUM proj = {tot} vs dim A_0 = {aHi-aT}  A0_SPLITS={tot==aHi-aT}")

if __name__=='__main__':
    for (n,N) in eval(sys.argv[1]): run(n,N)
