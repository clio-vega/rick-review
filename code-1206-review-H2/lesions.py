import sys, collections
sys.path.insert(0,'.')
from rev import *
from census import instances, F, gt_of

def gamma_lesioned(T, outer, inner, n, l, which):
    """which = ('sum1',q) drop term q from the first sum; ('sum2',q) from the second;
       ('trunc2',) truncate the second sum to q<=l-j (drops its last term);
       ('nocol0',) forget the convention c_{i,0}=inner_i."""
    inn = pad(inner, n)
    c = {}
    for i in range(1, l+1):
        c[(i,0)] = 0 if which[0]=='nocol0' else (inn[i-1] if i <= n else 0)
        for j in range(1, l+1): c[(i,j)] = 0
    for (r, col), v in T.items():
        c[(r, v)] = c.get((r, v), 0) + 1
    def g(i, j):
        if i < 1 or i > l: return 0
        return c.get((i, j), 0)
    rows = []
    for i in range(1, l+1):
        row = []
        for j in range(1, l+1):
            q1 = list(range(0, l-j+1))
            q2 = list(range(0, l-j+2))
            if which[0]=='sum1' and which[1] in q1: q1.remove(which[1])
            if which[0]=='sum2' and which[1] in q2: q2.remove(which[1])
            if which[0]=='trunc2': q2 = list(range(0, l-j+1))
            d = sum(g(l-j+i, q) for q in q1) - sum(g(l-j+1+i, q) for q in q2)
            if d < 0: return None
            row += [j]*d
        if row: rows.append(tuple(row))
        else: break
    return tuple(rows)

def sigma_lesioned(T, outer, inner, n, tie_below=True, desc=True, right_first=True):
    o, i = pad(outer, n), pad(inner, n)
    cur = dict(T); labels = {}
    order = []
    rows = range(n, 0, -1) if desc else range(1, n+1)
    for r in rows:
        cols = range(i[r-1], 0, -1) if right_first else range(1, i[r-1]+1)
        for cc in cols: order.append((r, cc))
    for (hr, hc) in order:
        hole = (hr, hc)
        while True:
            right = (hole[0], hole[1]+1); down = (hole[0]+1, hole[1])
            vr = cur.get(right); vd = cur.get(down)
            if vr is None and vd is None: break
            if vr is None: mv = down
            elif vd is None: mv = right
            elif vd < vr: mv = down
            elif vr < vd: mv = right
            else: mv = down if tie_below else right
            cur[hole] = cur.pop(mv); hole = mv
        labels[hole] = hr
    newinner = [0]*n
    for r in range(1, n+1):
        k = 0
        while (r, k+1) in cur: k += 1
        newinner[r-1] = k
    return labels, tuple(newinner), cur

def tau_inv_notransposed(B, outer, inner, n):
    """LESION of L4: use e_{ij}=c_{ij} (no transpose)."""
    o, inn = pad(outer,n), pad(inner,n)
    out = {}
    for r in range(1, n+1):
        entries = sorted(B[r-1]) if r-1 < len(B) else []
        if len(entries) != o[r-1]-inn[r-1]: return None
        for k, v in enumerate(entries): out[(r, inn[r-1]+k+1)] = v
    return out

def run(N, n, sizes=None):
    ctr = collections.Counter()
    glesions = [('trunc2',), ('sum2',0), ('sum1',0), ('nocol0',)]
    for (lam, mu, nu) in instances(N, n):
        if sizes is not None and sum(nu) not in sizes: continue
        L, M, NU = pad(lam,n), pad(mu,n), pad(nu,n)
        umu, ulam = canon(M), canon(L)
        for b in ssyt(L, n):
            w = read_word(b)+read_word(umu)
            if not (is_highest(w, n) and wt(w, n) == NU): continue
            ctr['elements'] += 1
            A = beta_CM(b, M, NU, n)
            cp, bp = C_map(b, umu, n)
            lab, newinner, moved = sigma_switch(A, NU, M, n)
            B = beta_CM(cp, L, NU, n)
            lw = lowest_of(w, n); a = sum(L)
            t = P_of(lw[a:])
            gl = gamma(A, NU, M, n, n)
            # --- gamma / telescoping lesions
            for wh in glesions:
                key = 'gammaLES %s' % (wh,)
                g2 = gamma_lesioned(A, NU, M, n, n, wh)
                ctr[key+' : well-formed'] += (g2 is not None)
                ctr[key+' : = gamma'] += (g2 == gl)
                ctr[key+' : = t'] += (g2 == t)
            # --- Sigma lesions
            for (tb, ds, rf, name) in [(False,True,True,'tie=right'),
                                       (True,True,False,'equal cells L->R'),
                                       (True,False,True,'increasing u-entry'),
                                       (False,False,False,'all three flipped')]:
                l2, ni2, _ = sigma_lesioned(A, NU, M, n, tie_below=tb, desc=ds, right_first=rf)
                ctr['SigmaLES %s : inner->lam' % name] += (ni2 == L)
                ctr['SigmaLES %s : H2 holds' % name] += (l2 == B and ni2 == L)
            # --- L4 lesion: no transpose
            t4 = tau_inv_notransposed(cp, NU, L, n)
            ctr['L4LES no transpose : shape ok'] += (t4 is not None)
            ctr['L4LES no transpose : = beta_CM'] += (t4 == B)
            # --- C lesion: drop xi on one factor
            try:
                xb2 = xi_tab(b, n)
                wq = read_word(umu) + read_word(xb2)     # xi dropped on u_mu
                u2 = xi_word(wq, n); m2 = sum(M)
                cq, bq = P_of(u2[:m2]), P_of(u2[m2:])
                if read_word(cq) == u2[:m2] and read_word(bq) == u2[m2:]:
                    ctr['CLES drop xi on right factor : = C'] += ((cq, bq) == (cp, bp))
                    ctr['CLES drop xi on right factor : parsed'] += 1
            except AssertionError:
                pass
    return ctr

if __name__ == '__main__':
    N = int(sys.argv[1]); n = int(sys.argv[2])
    c = run(N, n)
    for k, v in sorted(c.items()): print('%-52s %d' % (k, v))
