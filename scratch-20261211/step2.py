"""Step 2 checks: (a) #simples of H_N(0); (b) column-reading SYT descent count;
(c) {lambda_1<=n} downward-closed in dominance."""
import itertools
from fractions import Fraction
from conj_test import partitions, syt, descents, comp_to_desset

# (a) #simple H_N(0)-modules, computed as dim H/rad(H)  (H basic => = #simples)
def length(p): return sum(1 for a in range(len(p)) for b in range(a+1,len(p)) if p[a]>p[b])
def demprod(u,v,N):
    x=list(v); word=[]
    while True:
        for i in range(N-1):
            if x[i]>x[i+1]: x[i],x[i+1]=x[i+1],x[i]; word.append(i+1); break
        else: break
    word.reverse(); w=u
    for i in word:
        w2=list(w); w2[i-1],w2[i]=w2[i],w2[i-1]; w2=tuple(w2)
        if length(w2)>length(w): w=w2
    return w
P=10**9+7
for N in (2,3,4,5):
    S=list(itertools.permutations(range(1,N+1))); idx={w:i for i,w in enumerate(S)}; n=len(S)
    # left regular rep matrices of pi_u; radical = {x : trace-form degenerate}... use
    # rad = Jacobson radical: for a finite-dim algebra over Q, rad = {x : x nilpotent in H/..}
    # cheaper: H/rad is spanned by images; compute rad as the set killed by all 1-dim chars?
    # Use: dim H/rad = rank of the matrix of ALL irreducible characters is hard; instead
    # compute rad via the standard algorithm is heavy. Use the 2^{N-1} characters directly:
    chars=[]
    for eps in itertools.product((0,1),repeat=N-1):
        # chi(pi_w) = prod over a reduced word of w of eps  = [Des_?]  -> compute by rec
        val={}
        for w in S:
            # chi(pi_w): pi_w = product of pi_i over reduced word -> prod eps_i
            x=list(w); word=[]
            while True:
                for i in range(N-1):
                    if x[i]>x[i+1]: x[i],x[i+1]=x[i+1],x[i]; word.append(i+1); break
                else: break
            v=1
            for i in word: v*=eps[i-1]
            val[w]=v
        # verify multiplicativity chi(pi_u pi_v)=chi(pi_u)chi(pi_v)
        ok=all(val[demprod(u,v,N)]==val[u]*val[v] for u in S for v in S)
        chars.append((eps,ok,tuple(val[w] for w in S)))
    allok=all(c[1] for c in chars)
    distinct=len({c[2] for c in chars})
    print(f"N={N}: 1-dim characters pi_i->[i in J]: all multiplicative={allok}, "
          f"distinct={distinct} (=2^(N-1)={2**(N-1)}), #partitions={len(list(partitions(N)))}")

# (b) column-reading SYT has |D| = N - lambda_1
def colread(lam):
    lamp=[sum(1 for x in lam if x>i) for i in range(lam[0])]   # conjugate
    rows=[[] for _ in lam]; k=1
    for c,h in enumerate(lamp):
        for r in range(h): rows[r].append(k); k+=1
    return tuple(tuple(r) for r in rows)
bad=0; tot=0
for N in range(1,9):
    for lam in partitions(N):
        T=colread(lam); tot+=1
        if T not in syt(lam) or len(descents(T))!=N-lam[0]: bad+=1
print(f"\n(b) column-reading SYT valid and |D(s^c)|=N-lambda_1: violations {bad}/{tot}")

# (c) {lambda_1 <= n} downward closed in dominance
def dom(mu,lam):   # mu <= lam in dominance
    if sum(mu)!=sum(lam): return False
    a=b=0
    for k in range(max(len(mu),len(lam))):
        a+=mu[k] if k<len(mu) else 0; b+=lam[k] if k<len(lam) else 0
        if a>b: return False
    return True
bad=0; tot=0
for N in range(1,10):
    ps=list(partitions(N))
    for lam in ps:
        for mu in ps:
            if dom(mu,lam):
                tot+=1
                if mu[0]>lam[0]: bad+=1
print(f"(c) mu <= lam in dominance => mu_1 <= lam_1 (so {{lam_1<=n}} is a dominance DOWN-set):"
      f" violations {bad}/{tot}")
