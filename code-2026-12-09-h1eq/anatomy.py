"""Anatomy of B = End_S(V^{otimes N}) for general (n,N): exact basis over Q (Fraction),
then test the two structural claims
  (i) every b in B acts on K_J = T^{W_J} (|J|=r) as right multiplication by some h_J in H
  (ii) locate B/A : does it vanish on T_{>=r} = span{v_x : |D(x)|>=r} ?
Clio 2026-12-09."""
import sys, itertools
from fractions import Fraction
from collections import defaultdict, deque
sys.path.insert(0,'/home/clio/projects/reviews/code-2026-11-14-q77')
from core import move, weight, words_of_weight, asc, S_of, compositions, schur_basis
from hecke import perms, length, rmul_s, des_right, dem_right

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

def Dset(x):
    return frozenset(i for i in range(1,len(x)) if x[i-1]>=x[i])

def nullspace(rows, nvars):
    """exact nullspace basis over Q. rows: list of dict col->int."""
    piv={}   # col -> row (dict, normalised, pivot coeff 1)
    order=[]
    for r in rows:
        r={c:Fraction(v) for c,v in r.items() if v}
        while r:
            c=min(r)
            if c in piv:
                f=r[c]
                for cc,vv in piv[c].items():
                    nv=r.get(cc,Fraction(0))-f*vv
                    if nv: r[cc]=nv
                    else: r.pop(cc,None)
            else:
                inv=Fraction(1)/r[c]
                piv[c]={cc:vv*inv for cc,vv in r.items()}
                order.append(c); break
    pivcols=set(piv); free=[c for c in range(nvars) if c not in pivcols]
    # back-substitute to reduced row echelon
    for c in sorted(pivcols, reverse=True):
        row=piv[c]
        for c2 in sorted(pivcols):
            if c2<=c: continue
            if c2 in row:
                f=row[c2]
                for cc,vv in piv[c2].items():
                    nv=row.get(cc,Fraction(0))-f*vv
                    if nv: row[cc]=nv
                    else: row.pop(cc,None)
        piv[c]=row
    basis=[]
    for f in free:
        v=[Fraction(0)]*nvars; v[f]=Fraction(1)
        for c in pivcols:
            v[c]=-piv[c].get(f,Fraction(0))
        basis.append(v)
    return basis, len(pivcols)

def analyse(n,N,verbose=True):
    r=N-n
    Smaps=schur_basis(n,N)
    wts=list(compositions(N,n)); blocks={mu:words_of_weight(mu) for mu in wts}
    var={}
    for mu in wts:
        for a in blocks[mu]:
            for b in blocks[mu]: var[(a,b)]=len(var)
    rows=[]
    for mu,nu,phi in Smaps:
        inv=defaultdict(list)
        for x,y in phi.items(): inv[y].append(x)
        for w in blocks[mu]:
            for t in blocks[nu]:
                rr=defaultdict(int)
                rr[var[(t,phi[w])]]+=1
                for x in inv[t]: rr[var[(x,w)]]-=1
                rr={k:v for k,v in rr.items() if v}
                if rr: rows.append(rr)
    Bbasis, rk = nullspace(rows, len(var))
    dimB=len(Bbasis)
    # A: right multiplication by pi_u
    PN=perms(N)
    Arows=[]
    for u in PN:
        v=[0]*len(var)
        for mu in wts:
            for w in blocks[mu]:
                v[var[(pi_u_word(w,u,N),w)]]+=1
        Arows.append(v)
    # dim A
    def rankQ(vecs):
        piv={}
        cnt=0
        for vv in vecs:
            rr={i:Fraction(c) for i,c in enumerate(vv) if c}
            while rr:
                c=min(rr)
                if c in piv:
                    f=rr[c]
                    for cc,xx in piv[c].items():
                        nv=rr.get(cc,Fraction(0))-f*xx
                        if nv: rr[cc]=nv
                        else: rr.pop(cc,None)
                else:
                    iv=Fraction(1)/rr[c]; piv[c]={cc:xx*iv for cc,xx in rr.items()}; cnt+=1; break
        return cnt,piv
    dimA,pivA=rankQ(Arows)
    # which b in B are NOT in A: extend
    extra=[]
    cur=dict(pivA)
    for bb in Bbasis:
        rr={i:Fraction(c) for i,c in enumerate(bb) if c}
        red=dict(rr)
        while red:
            c=min(red)
            if c in cur:
                f=red[c]
                for cc,xx in cur[c].items():
                    nv=red.get(cc,Fraction(0))-f*xx
                    if nv: red[cc]=nv
                    else: red.pop(cc,None)
            else:
                iv=Fraction(1)/red[c]; cur[c]={cc:xx*iv for cc,xx in red.items()}
                extra.append(bb); break
    # does each b act as right-mult on K_J for |J|=r?  K_J = span{v_x : J subset D(x)}
    words_all=[(mu,x) for mu in wts for x in blocks[mu]]
    Jlist=[frozenset(J) for J in itertools.combinations(range(1,N),r)]
    def restr_is_rightmult(bvec,J):
        """is there h in H with b(v_x)=v_x h for every x with J subset D(x)?
           Solve for h in the pi-basis: unknowns c_u."""
        rws=[]
        for mu in wts:
            for x in blocks[mu]:
                if not J<=Dset(x): continue
                # b(v_x) = sum_t bvec[var[(t,x)]] v_t ; v_x h = sum_u c_u v_{x.pi_u}
                tgt=defaultdict(Fraction)
                for t in blocks[mu]: 
                    val=bvec[var[(t,x)]]
                    if val: tgt[t]+=val
                acc=defaultdict(dict)
                for ui,u in enumerate(PN):
                    t=pi_u_word(x,u,N); acc[t][ui]=acc[t].get(ui,0)+1
                for t in set(list(tgt)+list(acc)):
                    row=dict(acc.get(t,{})); row['rhs']=tgt.get(t,Fraction(0))
                    rws.append(row)
        # solve least: check consistency of linear system sum c_u A = rhs
        piv={}
        for row in rws:
            rr={k:Fraction(v) for k,v in row.items() if v}
            while rr:
                cs=[k for k in rr if k!='rhs']
                if not cs:
                    return False   # 0 = nonzero rhs
                c=min(cs)
                if c in piv:
                    f=rr[c]
                    for cc,vv in piv[c].items():
                        nv=rr.get(cc,Fraction(0))-f*vv
                        if nv: rr[cc]=nv
                        else: rr.pop(cc,None)
                else:
                    iv=Fraction(1)/rr[c]; piv[c]={cc:vv*iv for cc,vv in rr.items()}; break
        return True
    ok_all=True
    for bb in Bbasis:
        for J in Jlist:
            if not restr_is_rightmult(bb,J): ok_all=False; break
        if not ok_all: break
    # does B/A live only on the |D(x)| < r part?
    Tge = [(mu,x) for mu in wts for x in blocks[mu] if len(Dset(x))>=r]
    info=dict(n=n,N=N,r=r,U=len(var),dimA=dimA,dimB=dimB,
              dimT=sum(len(blocks[mu]) for mu in wts),
              dimTge_r=len(Tge),
              n_extra=len(extra),
              every_b_rightmult_on_K_J=ok_all)
    return info, Bbasis, extra, var, wts, blocks, Jlist

if __name__=='__main__':
    for (n,N) in [(2,3),(3,4),(2,4),(3,5),(2,5)]:
        info,_,_,_,_,_,_=analyse(n,N)
        print(info, flush=True)

def run(n,N):
    info,Bb,extra,var,wts,blocks,Jlist=analyse(n,N)
    print(info,flush=True)
    r=N-n
    # where does the extra (B/A) element live?
    for bb in extra:
        supp=[(t,x) for (t,x),i in var.items() if bb[i]]
        hi=[(t,x) for (t,x) in supp if len(Dset(x))>=r]
        lo=[(t,x) for (t,x) in supp if len(Dset(x))<r]
        print('  extra elt: support size',len(supp),' on cols x with |D(x)|>=r:',len(hi),
              ' with |D(x)|<r:',len(lo))
        print('   columns x with |D(x)|<r in support:',sorted(set(x for _,x in lo)))
        print('   columns x with |D(x)|>=r in support:',sorted(set(x for _,x in hi))[:12])
