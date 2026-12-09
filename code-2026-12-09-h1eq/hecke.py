"""H_N(0) in the pi-basis and pibar-basis, from definitions.
Right action on words in [n]^N: v_w.pi_i = v_{w s_i} if w_i<w_{i+1} else v_w.
Group S_N as tuples (one-line notation); Demazure product via left/right mult.
Clio 2026-12-09.
"""
import itertools, sys
from collections import defaultdict, deque
from fractions import Fraction

def perms(N): return list(itertools.permutations(range(1,N+1)))

def length(w):
    return sum(1 for i in range(len(w)) for j in range(i+1,len(w)) if w[i]>w[j])

def rmul_s(w,i):   # w * s_i : swap POSITIONS i,i+1 (1-indexed i)
    w=list(w); w[i-1],w[i]=w[i],w[i-1]; return tuple(w)
def lmul_s(w,i):   # s_i * w : swap VALUES i,i+1
    return tuple(i+1 if x==i else i if x==i+1 else x for x in w)

def dem_right(w,i):  # w * pi_i  (Demazure): w s_i if longer else w
    v=rmul_s(w,i); return v if length(v)>length(w) else w
def dem_left(w,i):   # pi_i * w
    v=lmul_s(w,i); return v if length(v)>length(w) else w

def des_left(w,N):   # {i : l(s_i w) < l(w)}  = Des(w^{-1})
    return {i for i in range(1,N) if length(lmul_s(w,i))<length(w)}
def des_right(w,N):
    return {i for i in range(1,N) if length(rmul_s(w,i))<length(w)}

def dem_prod(u,v,N):
    """u * v  (Demazure product) via reduced word of u applied on the left of v."""
    # reduced word of u (right-descent peeling)
    word=[]; x=list(u)
    while True:
        d=des_right(tuple(x),N)
        if not d: break
        i=min(d); word.append(i); x=list(rmul_s(tuple(x),i))
    # x == identity; u = s_{word[-1]} ... s_{word[0]} ? peel from right-descents:
    # w = w' s_i with l(w')<l(w) when i in Des_R(w). So u = s_{word[k-1]}...? build back:
    # we have u -> u s_{i1} -> ... -> e, so u = s? ; easier: reduced word read in reverse
    red=list(reversed(word))   # u = s_{red[0]} s_{red[1]} ... ? check below
    # verify
    t=tuple(range(1,N+1))
    for i in red: t=rmul_s(t,i)
    assert t==tuple(u), (u,red,t)
    res=tuple(v)
    # u*v: apply generators of u on the LEFT in order:  pi_{red[0]} * (pi_{red[1]} * ( ... * v))
    for i in reversed(red):
        res=dem_left(res,i)
    return res

def longest_parabolic(J,N):
    """longest element of <s_j : j in J>."""
    w=tuple(range(1,N+1)); changed=True
    while changed:
        changed=False
        for i in sorted(J):
            v=rmul_s(w,i)
            if length(v)>length(w): w=v; changed=True
    return w
