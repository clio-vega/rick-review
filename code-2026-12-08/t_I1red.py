from clio_prove302 import *
# Is the I_1 word (= Rick's reduced word for u with the single letter n DELETED) itself reduced?
# If so, Matsumoto gives I_1 = pibar_{u'} for an explicit u', with coefficient +1.
print("Is the letter-n-deleted word reduced? and does it spell the brute-forced u'?")
BF={(3,2):(2,1,4,0,3),(3,3):(2,1,0,5,4,3),(4,2):(3,2,5,1,0,4)}
print(f"{'(n,m)':>7} {'|I1 word|':>9} {'reduced?':>8} {'l(u\')':>6} {'u\' spelled':>30} {'matches brute force':>19}")
for n in range(2,8):
    for m in range(2,n+1):
        N=n+m
        wd = w0word(1,n-1)+w0word(n+1,n+m-1)+xword(n,m)
        perm,hit = spell(wd,N)
        red = (not hit) and len(wd)==inversions(perm)
        bf = BF.get((n,m))
        mt = "-" if bf is None else str(perm==bf)
        print(f"{str((n,m)):>7} {len(wd):>9} {str(red):>8} {inversions(perm):>6} {str(perm):>30} {mt:>19}")
