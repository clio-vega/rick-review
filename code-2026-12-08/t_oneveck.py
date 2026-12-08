from clio_prove302 import *
print("The single surviving vector in each lesioned (y not in H) block:")
print(f"{'(n,m)':>7} {'y':>2} {'the unique v with I1(v)!=0':>28} {'|I1(v)|':>7} {'I2(v)=0?':>8} {'l_1':>4}")
for n in range(3,6):
    for m in range(2,n+1):
        f1=I1_factors(n,m); f2=I2_factors(n,m); fa=a_factors(n,m)
        Hs=H_set(n,m)
        for y in range(1,n-m+2):           # y strictly outside H
            mu=wt(tuple(range(1,n+1))+(y,)+Hs,n)
            surv=[]
            for v in msperms(mu):
                if apply_word({v:1},f1): surv.append(v)
            assert len(surv)==1, (n,m,y,len(surv))
            v=surv[0]
            i1=apply_word({v:1},f1); i2=apply_word({v:1},f2)
            # l_1 = multiplicity of the first "tail" letter; tail = positions n+1..N
            tail=v[n:]
            l1=v.count(tail[0]) if tail else 0
            print(f"{str((n,m)):>7} {y:>2} {str(v):>28} {len(i1):>7} {str(len(i2)==0):>8} {l1:>4}")
