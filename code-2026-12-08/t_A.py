from clio_prove302 import *
print("(A) reducedness of bar-strip word, and length bookkeeping")
print(f"{'(n,m)':>8} {'|word|':>6} {'l(u)':>5} {'L_formula':>9} {'spells u?':>9} {'reduced?':>8}")
bad=[]
for n in range(2, 8):
    for m in range(2, n+1):
        N=n+m
        word = w0word(1,n-1)+[n]+w0word(n+1,n+m-1)+xword(n,m)
        perm, hit = spell(word, N)
        u = u_oneline(n,m)
        L = n*(n-1)//2 + 1 + m*(m-1)//2 + m*(n-m)
        ok = (not hit) and perm==u and len(word)==inversions(u)==L
        print(f"{str((n,m)):>8} {len(word):>6} {inversions(u):>5} {L:>9} {str(perm==u):>9} {str(not hit):>8}"
              + ("" if ok else "   <-- MISMATCH"))
        if not ok: bad.append((n,m))
print("bad:", bad if bad else "none")
