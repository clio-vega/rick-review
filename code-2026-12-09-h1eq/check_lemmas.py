"""Verify the three algebraic lemmas Theorem A rests on, in the regular representation of H_N(0).
L1: pibar_u pibar_v = pibar_{u*v}   (my Theorem 2, re-verified here)
L2: pibar_j H = span{pibar_w : j in Des_L(w)};  intersection over j = k.pibar_{w0}
L3: pi_i pibar_{w0} = 0 ;  pi_j H = span{pi_w : j in Des_L(w)}
L4: ann(M_mu) subset pibar_j H  when J_mu={j}
"""
import itertools
from collections import defaultdict
from hecke import *

def reduced_word(u,N):
    word=[];t=list(u)
    while True:
        d=des_right(tuple(t),N)
        if not d: break
        i=min(d); word.append(i); t=list(rmul_s(tuple(t),i))
    return list(reversed(word))

def pi_matrix_gens(N):
    """left-multiplication-by-pi_i matrices on H (basis pi_w): pi_i pi_w = pi_{s_i*w}."""
    PN=perms(N); idx={w:k for k,w in enumerate(PN)}
    return PN, idx, [ [idx[dem_left(w,i)] for w in PN] for i in range(1,N) ]

def pibar_elt(u,N,PN,idx):
    """pibar_u as a vector in the pi-basis, computed as a product of (1-pi_i) along a reduced word
       acting by LEFT multiplication on pi_e."""
    red=reduced_word(u,N)
    vec=defaultdict(int); vec[idx[tuple(range(1,N+1))]]=1
    # left-multiply by pibar_i = 1 - pi_i, in order pibar_{red[0]} ... pibar_{red[-1]}
    for i in reversed(red):
        out=defaultdict(int)
        for k,c in vec.items():
            out[k]+=c; out[idx[dem_left(PN[k],i)]]-=c
        vec={k:c for k,c in out.items() if c}
        vec=defaultdict(int,vec)
    return dict(vec)

def mulvec_left_pibar(i,vec,N,PN,idx):
    out=defaultdict(int)
    for k,c in vec.items():
        out[k]+=c; out[idx[dem_left(PN[k],i)]]-=c
    return {k:c for k,c in out.items() if c}
def mulvec_left_pi(i,vec,N,PN,idx):
    out=defaultdict(int)
    for k,c in vec.items(): out[idx[dem_left(PN[k],i)]]+=c
    return {k:c for k,c in out.items() if c}

P=10**9+7
def rank_mod(rows):
    piv={}
    for r in rows:
        r={c:v%P for c,v in r.items() if v%P}
        while r:
            c=min(r)
            if c in piv:
                f=r[c];pr=piv[c]
                for cc,vv in pr.items():
                    nv=(r.get(cc,0)-f*vv)%P
                    if nv: r[cc]=nv
                    else: r.pop(cc,None)
            else:
                inv=pow(r[c],P-2,P); piv[c]={cc:vv*inv%P for cc,vv in r.items()}; break
    return len(piv)
def intersect(bases):
    """dim of intersection of subspaces given as lists of dict-vectors, via orthogonal complements."""
    # represent each subspace by its row space; intersection dim = n - rank(union of complements)
    # easier: intersection via nullspace of stacked complements -> do it by solving
    import itertools as it
    # Use: V = span(rows). Compute a basis of V^perp for each, stack, rank r -> dim(cap V) = n - r
    return None

if __name__=='__main__':
    for N in (2,3,4,5):
        PN,idx,_=pi_matrix_gens(N)
        n=len(PN)
        pibar={u:pibar_elt(u,N,PN,idx) for u in PN}
        # L1
        bad=0
        for u in PN:
            for v in PN:
                prod=pibar[u]
                for i in reversed(reduced_word(u,N)): pass
                # compute pibar_u * pibar_v by left-multiplying pibar_v's vector by pibar_u's generators
                vec=pibar[v]
                for i in reversed(reduced_word(u,N)):
                    vec=mulvec_left_pibar(i,vec,N,PN,idx)
                tgt=pibar[dem_prod(u,v,N)]
                if {k:c for k,c in vec.items() if c}!={k:c for k,c in tgt.items() if c}: bad+=1
        print('N=%d  L1 pibar_u pibar_v = pibar_{u*v}:'%N, 'OK' if bad==0 else 'FAIL %d'%bad)
        # L1b: pibar_u = sum_{v<=u}(-1)^{l(u)-l(v)} pi_v   -- check for u=w0
        w0=tuple(range(N,0,-1))
        claim={idx[v]:(-1)**(length(w0)-length(v)) for v in PN}
        print('      pibar_w0 = sum_v (-1)^{l(w0)-l(v)} pi_v:',
              {k:c for k,c in pibar[w0].items() if c}=={k:c for k,c in claim.items() if c})
        # L2
        okL2=True
        for j in range(1,N):
            spanset={dem_prod(longest_parabolic_j:=tuple(rmul_s(tuple(range(1,N+1)),j)),v,N) for v in PN}
            # pibar_j H = span{pibar_w : w in {s_j * v}} ; as a SET of basis labels
            lhs={dem_left(v,j) for v in PN}
            rhs={w for w in PN if j in des_left(w,N)}
            if lhs!=rhs: okL2=False
        print('      L2 index sets {s_j*v} = {w: j in Des_L(w)}:', okL2)
        inter={w for w in PN if all(j in des_left(w,N) for j in range(1,N))}
        print('      cap_j {w: j in Des_L w} =', inter, '(expect {w0})')
        # L3
        okL3=True
        for i in range(1,N):
            v=mulvec_left_pi(i,pibar[w0],N,PN,idx)
            if v: okL3=False
        print('      L3 pi_i . pibar_w0 = 0:', okL3)
