#!/usr/bin/env python3
"""Blocked GF(p) rank of the annihilator constraint matrix at N=6.
float64 BLAS matmul is EXACT here: p^2 * ncols < 2^53."""
import numpy as np, math, sys
from itertools import permutations, product
src = open('rank_A0.py').read().split('def rows_for')[0]
exec(src)

def build_rows(Fs, word_ids, nperm):
    """Dedupe word-columns by canonical partition, then emit block indicator rows."""
    seen_sig = set(); rows = []
    for k in word_ids:
        col = Fs[:, k].tolist()
        lab = {}; can = []
        for x in col:
            if x not in lab: lab[x] = len(lab)
            can.append(lab[x])
        t = tuple(can)
        if t in seen_sig: continue
        seen_sig.add(t)
        nb = len(lab)
        R = np.zeros((nb, nperm), dtype=np.float64)
        R[np.asarray(can), np.arange(nperm)] = 1.0
        rows.append(R)
    return np.vstack(rows), len(seen_sig)

def rank_gfp(M, p, chunk=3000):
    """M: float64 0/1 matrix. Returns rank over GF(p)."""
    ncols = M.shape[1]
    Erows = np.zeros((0, ncols), dtype=np.float64)   # reduced echelon rows
    pivcols = []                                      # parallel to Erows
    for start in range(0, M.shape[0], chunk):
        B = np.mod(M[start:start+chunk], p)
        if len(pivcols):
            # B <- B - B[:,piv] @ E   (E has identity on pivot cols)
            B = np.mod(B - np.mod(B[:, pivcols] @ Erows, p), p)
        # eliminate within B
        for r in range(B.shape[0]):
            row = B[r]
            nz = np.nonzero(row)[0]
            if nz.size == 0: continue
            c = int(nz[0])
            inv = pow(int(row[c]), p-2, p)
            row = np.mod(row * inv, p)
            # clear column c from the rest of B and from E
            colB = B[:, c].copy(); colB[r] = 0
            if colB.any():
                B = np.mod(B - np.outer(colB, row), p)
            if len(pivcols):
                colE = Erows[:, c].copy()
                if colE.any():
                    Erows = np.mod(Erows - np.outer(colE, row), p)
            Erows = np.vstack([Erows, row[None, :]])
            pivcols.append(c)
            B[r] = 0
        if len(pivcols) == ncols: break
    return len(pivcols)

N = 6; n = 4
words, ACT = build(N, n); W = len(words)
cache = {(): np.arange(W, dtype=np.int16)}
def F(rw):
    if rw in cache: return cache[rw]
    prev = F(rw[:-1]); a = np.asarray(ACT[rw[-1]], dtype=np.int16)
    cache[rw] = a[prev]; return cache[rw]
Fs = np.stack([F(red_word(v)) for v in permutations(range(1, N+1))])
nperm = Fs.shape[0]
D = lambda x: sum(1 for i in range(1, N) if x[i-1] >= x[i])
allw = list(range(W)); ge2 = [k for k, x in enumerate(words) if D(x) >= 2]
print(f"N={N} n={n} |S_N|={nperm} |T|={W} |T>=2 basis|={len(ge2)}", flush=True)
out = {}
for label, ids in (("T", allw), ("T>=2", ge2)):
    M, nsig = build_rows(Fs, ids, nperm)
    print(f"  [{label}] {nsig} distinct partitions -> matrix {M.shape}", flush=True)
    rs = {}
    for p in (32749, 46337):
        rs[p] = rank_gfp(M.copy(), p)
        print(f"    rank mod {p} = {rs[p]}  -> dim ann = {nperm-rs[p]}", flush=True)
    out[label] = rs
    del M
Nf = math.factorial(N)
for p in (32749, 46337):
    dimA = out["T"][p]; dimA0 = out["T"][p] - out["T>=2"][p]
    print(f"\n  p={p}: dim A = {dimA} (predicted {Nf+2*N-N*N-2}) | "
          f"dim ann_H(T>=2) = {nperm-out['T>=2'][p]} (prop:annperp {2**N-N}) | "
          f"dim A_0 = {dimA0} (Clio formula {2**N+N-N*N-2})", flush=True)
