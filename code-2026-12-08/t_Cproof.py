from clio_prove302 import *
print("(ii) pibar_{w0[a,b]} kills v_w  <=>  positions a..b+1 of w have a repeated letter?")
bad=0; tot=0
for N in range(2,6):
    for a in range(1,N):
        for b in range(a,N):
            wd=[(i,1) for i in w0word(a,b)]
            for v in product(range(1,4),repeat=N):
                tot+=1
                blk=v[a-1:b+1]
                killed = not apply_word({v:1},wd)
                if killed != (len(set(blk))<len(blk)): bad+=1
print(f"   tested {tot} (block,word) pairs: {bad} counterexamples")
print()
print("(i) pibar_P / pibar_Q commute, and pibar_P preserves the tail (positions n+1..N)?")
bad2=bad3=tot2=0
for (n,m) in [(2,2),(3,2),(3,3),(4,2),(4,3),(4,4)]:
    N=n+m
    P=[(i,1) for i in w0word(1,n-1)]; Q=[(i,1) for i in w0word(n+1,n+m-1)]
    for v in product(range(1,n+1),repeat=N):
        tot2+=1
        if addvec(apply_word({v:1},P+Q), apply_word({v:1},Q+P), -1): bad2+=1
        if any(w[n:]!=v[n:] for w in apply_word({v:1},P)): bad3+=1
print(f"   tested {tot2} vectors: commute failures={bad2}, tail-change failures={bad3}")
print()
print("(iii) tail multiset {y} u H repeated  <=>  y in H ?")
ok=all((len(set((y,)+H_set(n,m)))<len((y,)+H_set(n,m))) == (y in H_set(n,m))
       for n in range(2,10) for m in range(2,n+1) for y in range(1,n+1))
print("   holds for all 2<=m<=n<=9:", ok)
