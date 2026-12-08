from clio_prove302 import *
def demazure(word,N):
    w=tuple(range(N))
    for i in word:
        if w[i-1]<w[i]: w=swap(w,i)
    return w
print("length law:  l(u) - l(delta) == n-m+1 (= L) ?")
bad=[]
for n in range(2,10):
    for m in range(2,n+1):
        N=n+m
        d=demazure(w0word(1,n-1)+w0word(n+1,n+m-1)+xword(n,m),N)
        lu=inversions(u_oneline(n,m)); ld=inversions(d)
        if lu-ld != n-m+1: bad.append(((n,m),lu-ld,n-m+1))
print("cases tested:", sum(1 for n in range(2,10) for m in range(2,n+1)), " violations:", bad if bad else "none")
