#!/usr/bin/env python3
"""Make dim A = 694 at N=6 EXACT over Q.
mod-p rank gives rank_Q >= 694.  For rank_Q <= 694 we exhibit 26 nullvectors
over Z and verify them with exact integer arithmetic."""
import numpy as np, math
from itertools import permutations, product
exec(open('rank_A0.py').read().split('def rows_for')[0])

N=6; n=4; p=46337
words, ACT = build(N,n); W=len(words)
cache={(): np.arange(W, dtype=np.int16)}
def F(rw):
    if rw in cache: return cache[rw]
    prev=F(rw[:-1]); a=np.asarray(ACT[rw[-1]], dtype=np.int16)
    cache[rw]=a[prev]; return cache[rw]
Fs=np.stack([F(red_word(v)) for v in permutations(range(1,N+1))]); nperm=Fs.shape[0]
Dd=lambda x: sum(1 for i in range(1,N) if x[i-1]>=x[i])
GE2=[k for k,x in enumerate(words) if Dd(x)>=2]
print("|T>=2 basis|",len(GE2))

# distinct partitions over ALL words
sigs=[]; seen=set()
for k in GE2:
    lab={}; can=[]
    for x in Fs[:,k].tolist():
        if x not in lab: lab[x]=len(lab)
        can.append(lab[x])
    t=tuple(can)
    if t not in seen: seen.add(t); sigs.append(can)
print("distinct partitions (T>=2):", len(sigs), flush=True)

# RREF mod p, incremental
E=np.zeros((0,nperm),dtype=np.int64); piv=[]
for can in sigs:
    nb=max(can)+1
    R=np.zeros((nb,nperm),dtype=np.int64); R[np.asarray(can),np.arange(nperm)]=1
    if piv: R=(R - R[:,piv] @ E) % p
    for r in range(R.shape[0]):
        row=R[r]; nz=np.nonzero(row)[0]
        if nz.size==0: continue
        c=int(nz[0]); row=(row*pow(int(row[c]),p-2,p))%p
        colB=R[:,c].copy(); colB[r]=0
        if colB.any(): R=(R - np.outer(colB,row))%p
        if piv:
            colE=E[:,c].copy()
            if colE.any(): E=(E - np.outer(colE,row))%p
        E=np.vstack([E,row[None,:]]); piv.append(c); R[r]=0
rank=len(piv); print("rank mod p =", rank, " dim nullspace =", nperm-rank, flush=True)

# nullspace basis from RREF: free columns
free=[c for c in range(nperm) if c not in set(piv)]
order=np.argsort(piv); Es=E[order]; pivs=sorted(piv)
NS=np.zeros((len(free),nperm),dtype=np.int64)
for j,fc in enumerate(free):
    NS[j,fc]=1
    for i,pc in enumerate(pivs): NS[j,pc]=(-Es[i,fc])%p
# symmetric lift
sym=np.where(NS> p//2, NS-p, NS)
print("lifted entry values present:", sorted(set(sym.ravel().tolist())), flush=True)

# EXACT verification over Z: every block-sum of every word-partition must vanish
bad=0
for can in sigs:
    can=np.asarray(can); nb=can.max()+1
    # block sums for all nullvectors at once
    S=np.zeros((sym.shape[0],nb),dtype=np.int64)
    np.add.at(S, (slice(None), can), sym)   # sum sym[:,v] into block can[v]
    bad += int(np.count_nonzero(S))
print("EXACT check: nonzero block-sums over Z =", bad, flush=True)
# independence over Q: these are independent mod p by construction (unit matrix on free cols)
print(f"=> dim ann_H(T) >= {sym.shape[0]} over Q, and rank_Q >= {rank}")
print(f"=> dim ann_H(T>=2) = {nperm-rank} EXACT (prop:annperp 2^N-N={2**N-N})" if bad==0 else "=> lift FAILED")
