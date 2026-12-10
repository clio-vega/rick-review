"""Structure of one layer: which x -> x' are realised by word maps, is the layer
module cyclic, and what does a solution basis look like?"""
import sys, itertools
from collections import defaultdict
sys.path.insert(0,'/home/clio/projects/reviews/code-2026-11-14-q77')
sys.path.insert(0,'/home/clio/projects/reviews/code-2026-12-09-h1eq')
from core import move, words_of_weight, asc, S_of, compositions
from reduce import Dset
from layers import word_maps, content

def run(n,N):
    r=N-n
    wts=list(compositions(N,n)); blocks={mu:words_of_weight(mu) for mu in wts}
    low=[x for mu in wts for x in blocks[mu] if len(Dset(x))<r]
    bylayer=defaultdict(list)
    for x in low: bylayer[Dset(x)].append(x)
    phis=word_maps(n,N)
    print(f"\n=== (n,N)=({n},{N}) r={r} ===")
    for K in sorted(bylayer,key=lambda K:(len(K),sorted(K))):
        L=sorted(bylayer[K]); Ls=set(L)
        print(f" layer D={sorted(K)}: {[''.join(map(str,x)) for x in L]}")
        reach=defaultdict(set)
        for x in L:
            for nu,u,phi in phis[content(x,n)]:
                y=phi[x]
                if y in Ls: reach[x].add(y)
        for x in L:
            print(f"   {''.join(map(str,x))} (cont {content(x,n)}, |M|={len(blocks[content(x,n)])})"
                  f" -> within-layer images: {sorted(''.join(map(str,y)) for y in reach[x])}")
        gens=[x for x in L if reach[x]==Ls]
        print(f"   cyclic generators (reach whole layer): "
              f"{[''.join(map(str,g)) for g in gens]}")

if __name__=='__main__':
    for (n,N) in eval(sys.argv[1]): run(n,N)
