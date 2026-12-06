import sys, itertools, collections
sys.path.insert(0,'.')
from rev import *

def F(s, p, b, mu, n):
    """F(s,p) = mu_s + #{letter s in rows 1..p of b}"""
    m = pad(mu, 2*n+2)
    v = m[s-1] if 1 <= s <= len(m) else 0
    for k, row in enumerate(b, start=1):
        if k <= p:
            v += sum(1 for x in row if x == s)
    return v

def gt_of(T, n):
    """GT pattern T(i,j) = #{letters <= i in row j}"""
    g = {}
    for i in range(1, n+1):
        for j in range(1, n+1):
            row = T[j-1] if j-1 < len(T) else ()
            g[(i,j)] = sum(1 for x in row if x <= i)
    return g

def instances(N, n):
    """all (lam, mu, nu) with |nu| <= N, <= n parts, lam,mu contained in nu, |lam|+|mu|=|nu|"""
    out = []
    for size in range(1, N+1):
        for nu in parts_le(size, n):
            for a in range(0, size+1):
                for lam in ([()] if a==0 else parts_le(a, n)):
                    for mu in ([()] if size-a==0 else parts_le(size-a, n)):
                        if contains(nu, mu, n) and contains(nu, lam, n):
                            out.append((lam, mu, nu))
    return out

def run(N, n, sizes=None, cmin=1, verbose=True, lesions=False, outfile=None):
    ctr = collections.Counter()
    fails = collections.defaultdict(list)
    insts = instances(N, n)
    per_n = collections.Counter(); per_n_el = collections.Counter()
    for (lam, mu, nu) in insts:
        if sizes is not None and sum(nu) not in sizes: continue
        L, M, NU = pad(lam,n), pad(mu,n), pad(nu,n)
        umu, ulam = canon(M), canon(L)
        hws = []
        for b in ssyt(L, n):
            w = read_word(b) + read_word(umu)
            if is_highest(w, n) and wt(w, n) == NU:
                hws.append(b)
        if not hws: continue
        if len(hws) < cmin: continue
        ctr['cells'] += 1
        per_n[sum(nu)] += 1
        for b in hws:
            ctr['elements'] += 1
            per_n_el[sum(nu)] += 1
            # --- beta_CM lands in LR(nu/mu; lam)
            A = beta_CM(b, M, NU, n)
            ok = skew_is_ssyt(A, NU, M, n) and is_highest(skew_read(A, NU, M, n), n) \
                 and skew_content(A, n) == L
            ctr['beta_CM in LR'] += ok
            if not ok: fails['beta_CM in LR'].append((lam,mu,nu,b))
            # --- C
            cp, bp = C_map(b, umu, n)
            ok = (bp == ulam)
            ctr["C(b (x) u_mu) = c' (x) u_lam"] += ok
            if not ok: fails['C form'].append((lam,mu,nu,b,cp,bp))
            # --- Sigma
            lab, newinner, moved = sigma_switch(A, NU, M, n)
            ctr['Sigma: inner shape -> lam'] += (newinner == L)
            ctr['Sigma: moved tableau = u_lam'] += (tuple(tuple(moved[(r,c)] for c in range(1,L[r-1]+1)) for r in range(1,n+1) if L[r-1]) == ulam)
            B = beta_CM(cp, L, NU, n)
            h2 = (lab == B)
            ctr['H2: Sigma(beta_CM b) = beta_CM(c)'] += h2
            if not h2: fails['H2'].append((lam,mu,nu,b))
            # --- Sigma(A) is LR(nu/lam; mu)
            ok = skew_is_ssyt(lab, NU, L, n) and is_highest(skew_read(lab, NU, L, n), n) \
                 and skew_content(lab, n) == M
            ctr['Sigma(A) in LR(nu/lam;mu)'] += ok
            # --- t from the crystal:  xi(b (x) u_mu) = c_lam (x) t
            w = read_word(b) + read_word(umu)
            lw = lowest_of(w, n)
            assert lw == xi_word(w, n), "lowest-weight shortcut disagrees with xi"
            a = sum(L)
            w1, w2 = lw[:a], lw[a:]
            cl, t = P_of(w1), P_of(w2)
            ok = (read_word(cl) == w1 and read_word(w2 and t) == w2)
            assert ok, "xi(hw) not a tensor of tableaux"
            ctr['first factor = xi(u_lam)'] += (cl == xi_tab(ulam, n) if ulam else cl == ())
            # --- L6: gamma_n(beta_CM b) = t
            gl = gamma(A, NU, M, n, n)
            ctr['L6: gamma_n(beta_CM b) = t'] += (gl == t)
            if gl != t: fails['L6'].append((lam,mu,nu,b,gl,t))
            # --- L6 closed form of Ptilde
            g = gt_of(t, n)
            okcf = all(g[(i,j)] == F(n-i+j, n-i, b, M, n) for i in range(1,n+1) for j in range(1,n+1))
            ctr['L6 closed form Ptilde = t'] += okcf
            if not okcf: fails['L6cf'].append((lam,mu,nu,b))
            # --- L4 / rho_2 = Sigma
            xg = xi_tab(gl, n) if gl else ()
            ctr['L7 on gamma output: z_n = xi'] += (z_m(gl, n) == xg if gl else 1)
            try:
                r2 = tau_inv_skew(xg, NU, L, n)
                ctr['rho_2 = Sigma'] += (r2 == lab)
                if r2 != lab: fails['rho2'].append((lam,mu,nu,b,r2,lab))
                ctr['L4: tau^-1 = beta_CM'] += (tau_inv_skew(cp, NU, L, n) == B)
            except AssertionError as e:
                fails['tau_inv'].append((lam,mu,nu,b,str(e)))
            # --- padding: gamma_l with l = ell(nu) vs gamma_n
            lnu = len([x for x in nu if x])
            gll = gamma(A, NU, M, n, lnu)
            ctr['gamma_l == gamma_n (l=ell(nu))'] += (gll == gl)
            if lnu < n:
                ctr['L5 instances (l<n)'] += 1
                ctr['L5: gamma_n = gamma_l + (n-l)'] += (shift(gll, n-lnu) == gl)
                # PV's own l: z_l(gamma_l(A)) must equal z_n(gamma_n(A))
                ctr['L5: z_l(gamma_l) = z_n(gamma_n)'] += (z_amb(gll, lnu, n) == z_amb(gl, n, n))
                # and PV's rho_2 computed at PV's own l must equal Sigma
                try:
                    r2l = tau_inv_skew(z_amb(gll, lnu, n), NU, L, n)
                    ctr['rho_2 at PV l = Sigma'] += (r2l == lab)
                    if r2l != lab: fails['rho2_at_l'].append((lam,mu,nu,b))
                except AssertionError as e:
                    fails['rho2_at_l_shape'].append((lam,mu,nu,b,str(e)))
            if lesions:
                # LESION a: drop the last term of the subtracted sum in gamma
                la = gamma_lesion_drop(A, NU, M, n, n, drop_q=None)
                # LESION c: forget c_{i,0} = mu_i
                ctr['lesion0 count'] += 1
    return ctr, fails, per_n, per_n_el
