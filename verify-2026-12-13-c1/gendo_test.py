#!/usr/bin/env python3
"""Test Rick's conjectured identity  dim End_A(M) = dim A + dim Ext^1_A(M,M)
on A = k[x]/(x^m) (symmetric, self-injective), M = A (+) M_j a generator.
dim Hom is computed by brute-force linear algebra (commuting with x)."""
from sympy import Matrix, zeros

def x_action(parts):
    """Block matrix of x on M = (+)_a k[x]/x^a, nilpotent Jordan blocks."""
    n = sum(parts); X = zeros(n, n); o = 0
    for a in parts:
        for i in range(a-1): X[o+i+1, o+i] = 1      # x * e_i = e_{i+1}
        o += a
    return X

def dim_hom(P, Q, m):
    """dim Hom_A(M_P, M_Q) = dim of f with f X_P = X_Q f, X nilpotent of order<=m."""
    XP, XQ = x_action(P), x_action(Q)
    nP, nQ = sum(P), sum(Q)
    rows = []
    for i in range(nQ):
        for j in range(nP):
            # coefficient of f_{kl} in (f XP - XQ f)_{ij}
            r = [0]*(nQ*nP)
            for l in range(nP): r[i*nP+l] += XP[l, j]
            for k in range(nQ): r[k*nP+j] -= XQ[i, k]
            rows.append(r)
    M = Matrix(rows)
    return nQ*nP - M.rank()

def ext1(a, b, m):
    """0<a<m: 0->M_{m-a}->A->M_a->0  =>  dim Ext^1 = min(m-a,b)+min(a,b)-b.  a=m: 0."""
    if a == m: return 0
    return min(m-a, b) + min(a, b) - b

print(" m  j | dimEnd(brute) dimEnd(formula) | dimA  dimExt1 | A+Ext1 | identity?")
for m in (2, 3, 4, 5):
    for j in range(1, m):
        P = [m, j]
        dE = dim_hom(P, P, m)
        dEf = m + 3*j
        dA = m
        # Ext^1(M,M) = Ext^1(M_j,A) + Ext^1(M_j,M_j)   (Ext^1(A,-) = 0)
        dX = ext1(j, m, m) + ext1(j, j, m)
        print(f" {m}  {j} |   {dE:3d}          {dEf:3d}        |  {dA:2d}     {dX:2d}    |  {dA+dX:3d}   | {dE == dA+dX}")
