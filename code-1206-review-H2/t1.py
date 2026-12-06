import sys; sys.path.insert(0,'.')
from rev import *

n=3
# --- xi sanity on SSYT(mu)
for mu in [(1,),(2,),(1,1),(2,1),(3,1),(2,2),(2,1,1)]:
    for T in ssyt(mu,n):
        X=xi_tab(T,n)
        assert shape(X)==tuple(x for x in mu if x), (mu,T,X)
        assert xi_tab(X,n)==T, ("xi not involutive",T)
        w,wx = wt(read_word(T),n), wt(read_word(X),n)
        assert wx==tuple(reversed(w)), ("weight not reversed",T,w,wx)
print("xi: involutive + weight-reversing on all SSYT, n=3  OK")

# --- L7: z_n == xi on tableaux
bad=0; tot=0
for n2 in (3,4):
    for size in range(1,6):
        for mu in parts_le(size,n2):
            for T in ssyt(mu,n2):
                tot+=1
                if z_m(T,n2)!=xi_tab(T,n2): bad+=1
print("L7  z_n == xi_crystal on SSYT: %d/%d agree"%(tot-bad,tot))

# --- the worked example, tex section 'Worked example'
n=3; nu=(3,2,1); lam=(2,1); mu=(2,1)
umu=canon(mu)
hw=[]
for b in ssyt(lam,n):
    w=read_word(b)+read_word(umu)
    if is_highest(w,n) and wt(w,n)==pad(nu,n): hw.append(b)
print("hw b for nu=(3,2,1),lam=mu=(2,1):",hw)
for b in hw:
    A=beta_CM(b,mu,nu,n)
    print("  b",b,"beta_CM rows",[ [A[(r,c)] for c in range(pad(mu,n)[r-1]+1,pad(nu,n)[r-1]+1)] for r in range(1,n+1)])
    cp,bp=C_map(b,umu,n)
    print("    C ->",cp,bp,"  (u_lam =",canon(lam),")")
    lab,newinner,_=sigma_switch(A,nu,mu,n)
    print("    Sigma labels",sorted(lab.items()),"newinner",newinner)
    B=beta_CM(cp,lam,nu,n)
    print("    beta_CM(c')",sorted(B.items()))
    print("    MATCH:",lab==B, " newinner==lam:",newinner==pad(lam,n))
