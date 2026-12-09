"""Reduced model for B = End_S(V^{otimes N}).  r = N-n.
Theorem (proved for all r):  b in B acts on K_J = T^{W_J} (|J|=r) as right mult by h_J.
Hence with T_{>=r} = span{v_x : |D(x)|>=r} = sum_J K_J :
   GLUE  G_r = {(a_J) in prod_J pi_{w_J}H : pi_{w_{J u J'}}(a_J-a_J')=0}       (candidate b|_{T>=r})
   DEFECT B_0 = {b in B : b|_{T>=r} = 0}, parametrised by c_x in M_{nu(x)} for |D(x)|<r
         conditions:  phi_u(c_x) = c_{psi_u(x)}   (c_y:=0 if |D(y)|>=r)
   A|_{T>=r} has dim  N! - dim ann_H(T_{>=r});   A_0 = ann_H(T_{>=r})/ann_H(T)
GLUE EXACT at level r  <=>  dim G_r = N! - dim ann_H(T_{>=r}).
If glue exact:  dim B = dim G_r + dim B_0  and  B/A = B_0/A_0.
"""
import sys, itertools
from collections import defaultdict
sys.path.insert(0,'/home/clio/projects/reviews/code-2026-11-14-q77')
from core import move, words_of_weight, asc, S_of, compositions
from hecke import perms, length, rmul_s, des_right, des_left, dem_prod, longest_parabolic

P=(1<<61)-1
def rank_mod(rows,p=P):
    piv={}
    for r in rows:
        r={c:v%p for c,v in r.items() if v%p}
        while r:
            c=min(r)
            if c in piv:
                f=r[c];pr=piv[c]
                for cc,vv in pr.items():
                    nv=(r.get(cc,0)-f*vv)%p
                    if nv: r[cc]=nv
                    else: r.pop(cc,None)
            else:
                inv=pow(r[c],p-2,p); piv[c]={cc:vv*inv%p for cc,vv in r.items()}; break
    return len(piv)

def reduced_word(u,N):
    word=[];t=list(u)
    while True:
        d=des_right(tuple(t),N)
        if not d: break
        i=min(d); word.append(i); t=list(rmul_s(tuple(t),i))
    return list(reversed(word))
def pi_u_word(x,u,N):
    for i in reduced_word(u,N): x=move(x,i)
    return x
def Dset(x): return frozenset(i for i in range(1,len(x)) if x[i-1]>=x[i])

def ann_dims(n,N,r):
    """dim ann_H(T), dim ann_H(T_{>=r}), dim A, dim A|T>=r  -- by rank over the word basis."""
    words=list(itertools.product(range(1,n+1),repeat=N))
    W=len(words); widx={w:k for k,w in enumerate(words)}
    hi=[x for x in words if len(Dset(x))>=r]
    PN=perms(N)
    rows_all=[];rows_hi=[]
    for u in PN:
        rows_all.append({widx[x]*W+widx[pi_u_word(x,u,N)]:1 for x in words})
        rows_hi.append({widx[x]*W+widx[pi_u_word(x,u,N)]:1 for x in hi})
    dA=rank_mod(rows_all); dAhi=rank_mod(rows_hi)
    return dict(dimA=dA, ann_T=len(PN)-dA, dimA_hi=dAhi, ann_hi=len(PN)-dAhi,
                dimT=W, dimT_hi=len(hi))

def glue_dim(N,r):
    """dim G_r."""
    PN=perms(N)
    Js=[frozenset(J) for J in itertools.combinations(range(1,N),r)]
    wJ={J:longest_parabolic(J,N) for J in Js}
    X={J:[w for w in PN if J<=des_left(w,N)] for J in Js}
    var={}
    for J in Js:
        for u in X[J]: var[(J,u)]=len(var)
    # also need longest elements of unions
    rows=[]
    for i,J in enumerate(Js):
        for J2 in Js[i+1:]:
            U=J|J2
            wU=longest_parabolic(U,N)
            acc=defaultdict(dict)
            for u in X[J]:
                t=dem_prod(wU,u,N); acc[t][var[(J,u)]]=acc[t].get(var[(J,u)],0)+1
            for u in X[J2]:
                t=dem_prod(wU,u,N); acc[t][var[(J2,u)]]=acc[t].get(var[(J2,u)],0)-1
            for t,rr in acc.items():
                rr={c:v for c,v in rr.items() if v}
                if rr: rows.append(rr)
    return len(var)-rank_mod(rows)

def defect_dim(n,N,r):
    """dim B_0 : c_x in M_{nu(x)} for |D(x)|<r, phi_u(c_x)=c_{psi_u(x)} (0 if |D|>=r)."""
    wts=list(compositions(N,n)); blocks={mu:words_of_weight(mu) for mu in wts}
    lowset={x for mu in wts for x in blocks[mu] if len(Dset(x))<r}
    if not lowset: return 0,0
    var={}
    for x in sorted(lowset):
        mu=tuple(sum(1 for c in x if c==i+1) for i in range(n))
        for t in blocks[mu]: var[(x,t)]=len(var)
    # build all phi_u out of each block (as word maps) once
    phis=defaultdict(list)   # mu -> list of (nu, dict word->word)
    for mu in wts:
        Smu=S_of(mu)
        v0=tuple(c for c,k in enumerate(mu,1) for _ in range(k))
        for nu in wts:
            for u in words_of_weight(nu):
                if not asc(u)<=Smu: continue
                phi={v0:u}; dq=[v0]
                while dq:
                    w=dq.pop()
                    for i in range(1,N):
                        w2=move(w,i); u2=move(phi[w],i)
                        if w2 in phi: assert phi[w2]==u2
                        else: phi[w2]=u2; dq.append(w2)
                phis[mu].append((nu,phi))
    rows=[]
    for x in sorted(lowset):
        mu=tuple(sum(1 for c in x if c==i+1) for i in range(n))
        for nu,phi in phis[mu]:
            y=phi[x]
            lowy = len(Dset(y))<r
            acc=defaultdict(dict)
            # phi(c_x) = sum_t c_x[t] v_{phi(t)}
            for t in blocks[mu]:
                s=phi[t]; acc[s][var[(x,t)]]=acc[s].get(var[(x,t)],0)+1
            if lowy:
                for s in blocks[nu]:
                    acc[s][var[(y,s)]]=acc[s].get(var[(y,s)],0)-1
            for s,rr in acc.items():
                rr={c:v for c,v in rr.items() if v}
                if rr: rows.append(rr)
    return len(var)-rank_mod(rows), len(var)

if __name__=='__main__':
    for (n,N) in [(2,3),(3,4),(4,5),(2,4),(3,5),(4,6),(2,5),(3,6)]:
        r=N-n
        a=ann_dims(n,N,r)
        g=glue_dim(N,r)
        d,nv=defect_dim(n,N,r)
        A0=a['ann_hi']-a['ann_T']
        print(f"(n,N)=({n},{N}) r={r} | dimA={a['dimA']} | A|T>=r={a['dimA_hi']} glue G_r={g} "
              f"GLUE_EXACT={g==a['dimA_hi']} | dimB_0={d} (vars {nv}) A_0={A0} "
              f"=> predicted dimB={g+d}  B/A={d-A0}", flush=True)
