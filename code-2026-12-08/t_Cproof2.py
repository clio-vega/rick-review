from clio_prove302 import *
print("Separate the two directions of (ii):")
rep_not_killed=0; killed_no_rep=0; tot=0
for N in range(2,6):
    for a in range(1,N):
        for b in range(a,N):
            wd=[(i,1) for i in w0word(a,b)]
            for v in product(range(1,4),repeat=N):
                tot+=1
                blk=v[a-1:b+1]
                rep=len(set(blk))<len(blk)
                killed= not apply_word({v:1},wd)
                if rep and not killed: rep_not_killed+=1
                if killed and not rep: killed_no_rep+=1
print(f"  tested {tot}")
print(f"  'repeated letter in block => KILLED'     : {rep_not_killed} counterexamples  <-- the direction (C) needs")
print(f"  'killed => repeated letter in block'     : {killed_no_rep} counterexamples  (expected: pibar also kills descents)")
print()
print("So the usable lemma is the ONE-WAY implication (call it R2'):")
print("   pibar_{w0[a,b]} annihilates any word with a repeated letter in positions a..b+1.")
print()
print("Now the full proposed proof of (C), tested END TO END on the lockstep blocks:")
print("   for y in H: tail {y} u H has a repeat (iii) ; pibar_P preserves the tail (i) ;")
print("   so pibar_Q kills every term (R2') ; hence I_1 . 1_{mu_y} = 0.")
bad=0; tot2=0
for (n,m) in [(2,2),(3,2),(3,3),(4,2),(4,3),(4,4),(5,2),(5,3)]:
    f1=I1_factors(n,m)
    for y in H_set(n,m):
        for v in msperms(mu_y(n,m,y)):
            tot2+=1
            if apply_word({v:1},f1): bad+=1
print(f"   I_1 . 1_mu_y over {tot2} basis vectors (2<=m<=n<=5): {bad} nonzero")
