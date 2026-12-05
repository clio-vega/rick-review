import sys, time
sys.path.insert(0,'/home/clio/projects/proofs/code-1205-Q585-H1')
from rot import census, mosaic_of, readout, rotate, g_of, sigma_fresh
from sig import sigma, tnorm, is_ss
from collections import Counter
N=int(sys.argv[1]); MN=int(sys.argv[2]) if len(sys.argv)>2 else 1; CAP=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
st=Counter(); t0=time.time()
for lam,mu,nt,T,c in census(N,MN):
    if st['n']>=CAP: break
    st['n']+=1
    P=mosaic_of(T,nt); _,K=readout(P,0,-1,'S'); _,PG=readout(P,1,-1,'W')
    st['kappa(P)==T exact']+= K==T
    rect,S=sigma(K,mu)
    st['Sigma_mine output semistandard']+= is_ss(S)
    st['Sigma_mine content = mu']+= sorted(S.values())==sorted(r+1 for r,m in enumerate(mu) for _ in range(m))
    st['P1 PhiG == Sigma_mine(kappa) (transl)']+= tnorm(PG)==tnorm(S)
    st['P1x PhiG == Sigma_mine(kappa) EXACT']+= PG==S
    st['P5 Sigma_mine == sigma_fresh']+= tnorm(sigma_fresh(K,mu)[1])==tnorm(S)
    Q,_=rotate(P,1); gQ=g_of(Q)
    st['P2 g(rho^-1 P)==kappa EXACT']+= gQ==K
    st['P2t g(rho^-1 P)==kappa transl']+= tnorm(gQ)==tnorm(K)
    try:
        Q2,_=rotate(P,2); g2=g_of(Q2); st['P3 n defined']+=1
        st['P3 lesion rho: g(rho P)==kappa transl']+= tnorm(g2)==tnorm(K)
        st['P3 lesion rho: Sigma(g(rho P))==PhiG']+= tnorm(sigma(g2,mu)[1])==tnorm(PG) if all(True for _ in [0]) else 0
    except Exception as ex: st['P3 undefined '+type(ex).__name__]+=1
    try:
        g1=g_of(P); st['P4 n defined']+=1
        st['P4 lesion id: g(P)==kappa transl']+= tnorm(g1)==tnorm(K)
    except Exception as ex: st['P4 undefined '+type(ex).__name__]+=1
for k,v in sorted(st.items()): print(k,v)
print('secs',round(time.time()-t0))
