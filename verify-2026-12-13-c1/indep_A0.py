#!/usr/bin/env python3
"""
Independent reconstruction of dim A_0 = dim ann_H(T_{>=2}) / ann_H(T), N = n+2.
Written from the definitions, NOT from Rick's script.

A = image(H_N(0) -> End_k(T)), T = V^{otimes N}, V = k^n.
pi_i acts on words: v_w . pi_i = v_{w s_i} if w_i < w_{i+1}, else v_w.
P_v := matrix of pi_v (the graph of the function f_v : words -> words).
dim A = dim span{P_v} ; dim ann_H(T) = N! - dim A.
Likewise for T_{>=2} = span{v_x : |D(x)| >= 2}, D(x) = {i : x_i >= x_{i+1}}.
dim A_0 = rank_T - rank_{T>=2}   (both ranks in the N!-column system).
"""
import sys
from itertools import permutations, product

def build(N, n):
    words = list(product(range(1, n+1), repeat=N))
    widx = {w: k for k, w in enumerate(words)}
    W = len(words)
    # action of pi_i on word indices
    ACT = {}
    for i in range(1, N):
        a = [0]*W
        for w, k in widx.items():
            if w[i-1] < w[i]:
                a[k] = widx[w[:i-1] + (w[i], w[i-1]) + w[i+1:]]
            else:
                a[k] = k
        ACT[i] = a
    return words, widx, ACT

def red_word(v):
    """A reduced word: bubble-sort v to identity, leftmost descent first."""
    v = list(v); N = len(v); word = []
    while True:
        f = None
        for i in range(1, N):
            if v[i-1] > v[i]:
                f = i; break
        if f is None: break
        v[f-1], v[f] = v[f], v[f-1]
        word.append(f)
    return tuple(reversed(word))

def action_functions(N, n):
    """f_v as a tuple of word-indices, for every v in S_N. Memoised on prefixes."""
    words, widx, ACT = build(N, n)
    W = len(words)
    cache = {(): tuple(range(W))}
    def F(rw):
        if rw in cache: return cache[rw]
        prev = F(rw[:-1]); a = ACT[rw[-1]]
        res = tuple(a[x] for x in prev)
        cache[rw] = res
        return res
    out = {}
    for v in permutations(range(1, N+1)):
        out[v] = F(red_word(v))
    return words, out

def main(N):
    n = N - 2
    words, F = action_functions(N, n)
    perms = sorted(F)
    print(f"=== N={N}, n={n}:  |S_N|={len(perms)}, |T|={len(words)}")
    # KEY TEST: is dim span{P_v} just the number of DISTINCT action functions?
    distinct_all = len(set(F.values()))
    D = lambda x: [i for i in range(1, N) if x[i-1] >= x[i]]
    ge2 = [k for k, x in enumerate(words) if len(D(x)) >= 2]
    # restrict each f_v to the T_{>=2} coordinates
    distinct_ge2 = len(set(tuple(f[k] for k in ge2) for f in F.values()))
    print(f"  #distinct f_v on ALL of T      = {distinct_all}")
    print(f"  #distinct f_v on T_(>=2) only  = {distinct_ge2}")
    print(f"  difference                     = {distinct_all - distinct_ge2}")
    print(f"  Clio formula 2^N+N-N^2-2       = {2**N + N - N*N - 2}")
    print(f"  corrected dim A = N!+2N-N^2-2  = {__import__('math').factorial(N)+2*N-N*N-2}")

if __name__ == "__main__":
    for N in [int(x) for x in sys.argv[1:]] or [4, 5]:
        main(N)
