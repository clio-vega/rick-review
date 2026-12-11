"""Is the Nakayama automorphism of H_N(0) the diagram automorphism pi_i -> pi_{N-i}?
Tested against Clio's own Frobenius form lambda(pi_w)=[w=w_0] (thm:frob, [II]).
Nakayama nu is defined by tau(ab) = tau(b nu(a)).  Candidate: nu(pi_u) = pi_{w0 u w0}."""
import itertools
def length(w): return sum(1 for i in range(len(w)) for j in range(i+1,len(w)) if w[i]>w[j])
def rmul(w,i):  # right mult by s_i (1-based i), i.e. swap positions i,i+1
    w=list(w); w[i-1],w[i]=w[i],w[i-1]; return tuple(w)
def dem(u,v,N):
    """Demazure product u*v via a reduced word of v."""
    word=[]; x=list(v)
    # bubble-sort v to identity, recording s_i; reversed gives a reduced word for v
    changed=True
    while True:
        for i in range(N-1):
            if x[i]>x[i+1]:
                x[i],x[i+1]=x[i+1],x[i]; word.append(i+1); break
        else: break
    word.reverse()              # v = s_{word[0]} ... s_{word[-1]}
    w=u
    for i in word:
        w2=rmul(w,i)
        if length(w2)>length(w): w=w2
    return w

for N in range(2,7):
    S=list(itertools.permutations(range(1,N+1)))
    w0=tuple(range(N,0,-1))
    # diagram automorphism on permutations: conjugation by w0  (s_i -> s_{N-i})
    def conj(u): return tuple(w0[u[w0[k]-1]-1] for k in range(N))
    # sanity: conj(s_i) == s_{N-i}
    ident=tuple(range(1,N+1))
    sane=all(conj(rmul(ident,i))==rmul(ident,N-i) for i in range(1,N))
    bad_nak=0; bad_sym=0; tot=0
    for u in S:
        cu=conj(u)
        for v in S:
            tot+=1
            lhs = (dem(u,v,N)==w0)                 # tau(pi_u pi_v)
            rhs = (dem(v,cu,N)==w0)                # tau(pi_v nu(pi_u))
            if lhs!=rhs: bad_nak+=1
            if lhs != (dem(v,u,N)==w0): bad_sym+=1 # symmetry test (for contrast)
    print(f"N={N}: conj(s_i)=s_(N-i): {sane} | "
          f"Nakayama=diagram-aut violations {bad_nak}/{tot} | "
          f"symmetric-Frobenius violations {bad_sym}/{tot}")
