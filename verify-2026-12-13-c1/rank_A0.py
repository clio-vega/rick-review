#!/usr/bin/env python3
"""Exact + mod-p ranks for dim A and dim A_0.  Independent of Rick's script."""
import sys, math
from itertools import permutations, product
from fractions import Fraction
sys.setrecursionlimit(10000)

def build(N, n):
    words = list(product(range(1, n+1), repeat=N))
    widx = {w: k for k, w in enumerate(words)}
    W = len(words)
    ACT = {}
    for i in range(1, N):
        a = [0]*W
        for w, k in widx.items():
            a[k] = widx[w[:i-1]+(w[i], w[i-1])+w[i+1:]] if w[i-1] < w[i] else k
        ACT[i] = a
    return words, ACT

def red_word(v):
    v = list(v); N = len(v); word = []
    while True:
        f = None
        for i in range(1, N):
            if v[i-1] > v[i]: f = i; break
        if f is None: break
        v[f-1], v[f] = v[f], v[f-1]; word.append(f)
    return tuple(reversed(word))

def action_functions(N, n):
    words, ACT = build(N, n); W = len(words)
    cache = {(): tuple(range(W))}
    def F(rw):
        if rw in cache: return cache[rw]
        prev = F(rw[:-1]); a = ACT[rw[-1]]
        cache[rw] = tuple(a[x] for x in prev); return cache[rw]
    return words, [F(red_word(v)) for v in permutations(range(1, N+1))]

def rows_for(Fs, word_ids, nperm):
    """Yield sparse rows (lists of column indices) of the constraint matrix."""
    for k in word_ids:
        bucket = {}
        for v in range(nperm):
            bucket.setdefault(Fs[v][k], []).append(v)
        for cols in bucket.values():
            if len(cols) < nperm:      # the all-ones row is shared; keep anyway
                yield cols
            else:
                yield cols

def rank_modp(Fs, word_ids, nperm, p):
    piv = {}                      # pivot col -> normalised dense row (list mod p)
    rank = 0
    for cols in rows_for(Fs, word_ids, nperm):
        row = [0]*nperm
        for c in cols: row[c] = 1
        for c in range(nperm):
            if row[c] == 0: continue
            if c in piv:
                f = row[c]; pr = piv[c]
                for j in range(c, nperm):
                    if pr[j]: row[j] = (row[j] - f*pr[j]) % p
            else:
                inv = pow(row[c], p-2, p)
                piv[c] = [(x*inv) % p for x in row]
                rank += 1; break
    return rank

def rank_exact(Fs, word_ids, nperm):
    piv = {}; rank = 0
    for cols in rows_for(Fs, word_ids, nperm):
        row = [Fraction(0)]*nperm
        for c in cols: row[c] = Fraction(1)
        for c in range(nperm):
            if row[c] == 0: continue
            if c in piv:
                f = row[c]; pr = piv[c]
                for j in range(c, nperm):
                    if pr[j]: row[j] -= f*pr[j]
            else:
                inv = 1/row[c]
                piv[c] = [x*inv for x in row]
                rank += 1; break
    return rank

def main(N, exact):
    n = N-2
    words, Fs = action_functions(N, n)
    nperm = len(Fs); Nfact = math.factorial(N)
    D = lambda x: sum(1 for i in range(1, N) if x[i-1] >= x[i])
    allw = list(range(len(words)))
    ge2 = [k for k, x in enumerate(words) if D(x) >= 2]
    print(f"=== N={N} n={n}: |S_N|={nperm} |T|={len(words)} |T>=2 basis|={len(ge2)}", flush=True)
    res = {}
    for label, ids in (("T", allw), ("T>=2", ge2)):
        if exact:
            r = rank_exact(Fs, ids, nperm); tag = "exact/Q"
        else:
            r = rank_modp(Fs, ids, nperm, 1000003); tag = "mod 1000003"
        res[label] = r
        print(f"  rank({label}) = {r}  [{tag}]  -> dim ann_H({label}) = {nperm-r}", flush=True)
    dimA = res["T"]; dimA0 = res["T"] - res["T>=2"]
    print(f"  dim A   = {dimA}   (corrected closed form N!+2N-N^2-2 = {Nfact+2*N-N*N-2})", flush=True)
    print(f"  dim A_0 = {dimA0}  (Clio formula 2^N+N-N^2-2 = {2**N+N-N*N-2})", flush=True)
    print(f"  dim ann_H(T>=2) = {nperm-res['T>=2']}  (prop:annperp 2^N-N = {2**N-N})", flush=True)

if __name__ == "__main__":
    ex = "--exact" in sys.argv
    for N in [int(a) for a in sys.argv[1:] if a.isdigit()]:
        main(N, ex)
