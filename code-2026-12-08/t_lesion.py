from clio_prove302 import *
import sys
# assert the I_2 word is PURELY pibar (brief's cold-read item: no pi sneaking in)
for n in range(2,8):
    for m in range(2,n+1):
        assert all(b==1 for _,b in I2_factors(n,m)), (n,m)
        assert sum(1 for _,b in a_factors(n,m) if b==0)==1
print("CHECK: I_2 word is purely pibar in all 21 cases; a_{n,m} has exactly ONE unbarred factor (pi_n).")
print()
print("LESION: the proof consumes 'y in H=[n-m+2,n]' ONLY in step (C). Move y out of H,")
print("keeping the weight-word shape (1..n, y, H). Does the conclusion survive?")
print(f"{'(n,m)':>7} {'y':>2} {'in H':>5} {'|block|':>8} {'thm fails':>9} {'I1!=0':>7} {'score':>9}")
for n in range(3,6):
    for m in range(2,n+1):
        fa=a_factors(n,m); f2=I2_factors(n,m); f1=I1_factors(n,m)
        Hs=H_set(n,m)
        for y in range(1,n+1):
            word=tuple(range(1,n+1))+(y,)+Hs
            mu=wt(word,n)
            blk=msperms(mu)
            err=0; e1=0
            for v in blk:
                if addvec(apply_word({v:1},fa), apply_word({v:1},f2), +1): err+=1
                if apply_word({v:1},f1): e1+=1
            inH = y in Hs
            print(f"{str((n,m)):>7} {y:>2} {str(inH):>5} {len(blk):>8} {err:>9} {e1:>7} {str(err)+'/'+str(len(blk)):>9}"
                  + ("" if inH else ("   <-- LESIONED" + ("  (survives!)" if err==0 else "  (breaks)"))))
            sys.stdout.flush()
