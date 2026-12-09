"""Verify the r=1 (N=n+1) reduction:
  ann_H(T) = k.pibar_{w0};  dim A = N!-1;
  B  ~  {(a_j) in prod_j pi_j H : pi_{w_jk}(a_j-a_k)=0 all j<k};
  and H^1 of  H -> (+)_j pi_j H -> (+)_{j<k} pi_{w_jk} H  is 0.
All linear algebra over Q with Fraction-free integer Gaussian elimination mod a big prime.
"""
import sys, itertools
from collections import defaultdict, deque
from hecke import *

P=10**9+7
def rank_mod(rows):
    piv={}
    for r in rows:
        r={c:v%P for c,v in r.items() if v%P}
        while r:
            c=min(r)
            if c in piv:
                f=r[c]; pr=piv[c]
                for cc,vv in pr.items():
                    nv=(r.get(cc,0)-f*vv)%P
                    if nv: r[cc]=nv
                    else: r.pop(cc,None)
            else:
                inv=pow(r[c],P-2,P)
                piv[c]={cc:vv*inv%P for cc,vv in r.items()}
                break
    return len(piv)

def longest_parabolic(J,N):
    """longest element of <s_j : j in J> as a permutation (acts on positions/values)."""
    w=tuple(range(1,N+1))
    changed=True
    while changed:
        changed=False
        for i in sorted(J):
            v=rmul_s(w,i)
            if length(v)>length(w): w=v; changed=True
    return w

# ---------- 1. ann(T) and dim A, by brute force on V^{otimes N} ----------
def move(w,i):
    if w[i-1]<w[i]: return w[:i-1]+(w[i],w[i-1])+w[i+1:]
    return w
def act_pi_word(x,i): return move(x,i)
def pi_u_on_word(x,u,N):
    """v_x . pi_u  where u in S_N: apply reduced word of u on the right, in order."""
    word=[];t=list(u)
    while True:
        d=des_right(tuple(t),N)
        if not d: break
        i=min(d); word.append(i); t=list(rmul_s(tuple(t),i))
    red=list(reversed(word))
    for i in red: x=move(x,i)
    return x

def dimA_and_ann(n,N):
    words=list(itertools.product(range(1,n+1),repeat=N))
    PN=perms(N)
    widx={w:k for k,w in enumerate(words)}
    # matrix: rows indexed by u in S_N, cols by (x -> image), entry 1 at (x, pi_u(x))
    rows=[]
    for u in PN:
        r={}
        for x in words:
            r[widx[x]*len(words)+widx[pi_u_on_word(x,u,N)]]=1
        rows.append(r)
    dA=rank_mod(rows)
    return dA, len(PN)-dA

# ---------- 2. pibar basis facts ----------
def pibar_in_pi_basis(u,N):
    """pibar_u = sum_{v<=u} (-1)^{l(u)-l(v)} pi_v   -- TEST this, don't assume."""
    pass

def pibar_w0_kills(n,N):
    """compute v_x . pibar_{w0} by applying pibar along a reduced word of w0."""
    words=list(itertools.product(range(1,n+1),repeat=N))
    w0=tuple(range(N,0,-1))
    word=[];t=list(w0)
    while True:
        d=des_right(tuple(t),N)
        if not d: break
        i=min(d); word.append(i); t=list(rmul_s(tuple(t),i))
    red=list(reversed(word))
    allzero=True
    for x in words:
        vec={x:1}
        for i in red:
            out=defaultdict(int)
            for w,c in vec.items():
                out[w]+=c; out[move(w,i)]-=c
            vec={w:c for w,c in out.items() if c}
        if vec: allzero=False
    return allzero

# ---------- 3. the Cech complex ----------
def cech_dims(N):
    PN=perms(N)
    X={j:[w for w in PN if j in des_left(w,N)] for j in range(1,N)}
    pairs=[(j,k) for j in range(1,N) for k in range(j+1,N)]
    wjk={(j,k):longest_parabolic({j,k},N) for (j,k) in pairs}
    Xjk={p:[w for w in PN if set(p)<=des_left(w,N)] for p in pairs}
    # verify pi_{w_J} H = span{pi_w : J subset Des_L(w)}
    for p in pairs:
        img={dem_prod(wjk[p],v,N) for v in PN}
        assert img==set(Xjk[p]), ('pi_wJ H basis mismatch',p)
    for j in range(1,N):
        img={dem_prod(longest_parabolic({j},N),v,N) for v in PN}
        assert img==set(X[j]), ('pi_j H basis mismatch',j)
    # variables alpha[j][u]
    var={}; 
    for j in range(1,N):
        for u in X[j]: var[(j,u)]=len(var)
    rows=[]
    for (j,k) in pairs:
        tidx={t:i for i,t in enumerate(Xjk[(j,k)])}
        acc=defaultdict(dict)
        for u in X[j]:
            t=dem_prod(wjk[(j,k)],u,N); acc[t][var[(j,u)]]=acc[t].get(var[(j,u)],0)+1
        for u in X[k]:
            t=dem_prod(wjk[(j,k)],u,N); acc[t][var[(k,u)]]=acc[t].get(var[(k,u)],0)-1
        for t,r in acc.items():
            r={c:v for c,v in r.items() if v}
            if r: rows.append(r)
    nv=len(var)
    rk=rank_mod(rows)
    dimB=nv-rk
    # dim A via the complex: rank of d0 : H -> (+) pi_j H
    rows0=[]
    for w in PN:
        r={}
        for j in range(1,N):
            u=dem_prod(longest_parabolic({j},N),w,N)
            r[var[(j,u)]]=r.get(var[(j,u)],0)+1
        rows0.append(r)
    dimA=rank_mod(rows0)
    return dict(N=N,sum_Xj=nv,dimB=dimB,dimA=dimA,fact=len(PN))

if __name__=='__main__':
    for N in (2,3,4,5,6):
        d=cech_dims(N)
        d['Nfact_minus_1']=d['fact']-1
        print(d, 'EXACT(H^1=0)?', d['dimA']==d['dimB'], flush=True)
    print()
    for (n,N) in [(1,2),(2,3),(3,4),(4,5)]:
        dA,dann=dimA_and_ann(n,N)
        print((n,N),'dim A =',dA,' (N!-1 =',len(perms(N))-1,')  dim ann =',dann,
              ' pibar_w0 kills T:',pibar_w0_kills(n,N), flush=True)
