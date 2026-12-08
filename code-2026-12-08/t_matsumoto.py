from clio_prove302 import *
# Step (B) claims I_2 = pibar_{u(n,m)} by Matsumoto. Test word-independence:
# build a DIFFERENT reduced word for u(n,m) (greedy bubble-sort), compare operators on the block.
def other_reduced_word(u):
    """decompose u by repeatedly applying the LEFTMOST descent-fixing swap (bubble sort);
    returns a reduced word w with spell(w)=u, generically different from Rick's."""
    N=len(u); target=list(u); word=[]
    cur=list(range(N))
    # sort cur into target by adjacent swaps on ascents, recording generators
    # simpler: find reduced word of u via its inversion table, right-to-left
    perm=list(u); w=[]
    # bubble sort perm to identity, recording swaps; reverse gives reduced word for u
    p=list(u); swaps=[]
    changed=True
    while True:
        done=True
        for i in range(N-1):
            if p[i]>p[i+1]:
                p[i],p[i+1]=p[i+1],p[i]; swaps.append(i+1); done=False
                break
        if done: break
    return list(reversed(swaps))

print("(B) Matsumoto cross-check: pibar along Rick's word vs an independent reduced word of u")
print(f"{'(n,m)':>7} {'l(u)':>5} {'alt word reduced&spells u':>26} {'ops agree on block':>19}")
for n in range(2,6):
    for m in range(2,n+1):
        N=n+m; u=u_oneline(n,m)
        alt=other_reduced_word(u)
        perm,hit=spell(alt,N)
        ok_word=(not hit) and perm==u and len(alt)==inversions(u)
        rick=[(i,1) for i in (w0word(1,n-1)+[n]+w0word(n+1,n+m-1)+xword(n,m))]
        altf=[(i,1) for i in alt]
        same=True; nb=0
        for y in H_set(n,m):
            for v in msperms(mu_y(n,m,y)):
                nb+=1
                if addvec(apply_word({v:1},rick), apply_word({v:1},altf), -1): same=False; break
            if not same: break
        # also compare as different words: are they actually different?
        diff = (alt != (w0word(1,n-1)+[n]+w0word(n+1,n+m-1)+xword(n,m)))
        print(f"{str((n,m)):>7} {inversions(u):>5} {str(ok_word)+(' (distinct word)' if diff else ' (SAME word)'):>26} {str(same):>19}")
