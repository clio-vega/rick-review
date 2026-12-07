"""Reproduce the tex's lesion table independently; test the 'void' lesion's
voidness; run replacement lesions; and test the UNPROVED step of lem:std
(that standardisation commutes with an inward slide)."""
import sys
import fresh as F
from census import triples

def std_tie_desc(Fil):
    """Standardisation with ties broken by DECREASING column (lesion on lem:C /
    lem:std's secondary order)."""
    order = sorted(Fil, key=lambda rc: (Fil[rc], -rc[1]))
    return {rc: i+1 for i, rc in enumerate(order)}

def beta_CM_desc(b, lam, mu, nu):
    """Lesion: each row's entries in weakly DECREASING order."""
    out = {}
    for r in range(len(nu)):
        vals = []
        for k in range(len(b)):
            vals.extend([k+1]*sum(1 for x in b[k] if x == r+1))
        vals.sort(reverse=True)
        lo = F.part(mu, r)
        for i, v in enumerate(vals): out[(r, lo+i)] = v
    return out

def beta_CM_untransposed(b, lam, mu, nu):
    """The brief's 'untransposed' lesion: row k of the skew shape gets entry r
    once for each letter r in row k of b.  Returns None if shapes disagree."""
    rowlen = [sum(1 for x in b[k] for _ in (0,)) for k in range(len(b))]
    need = [nu[r]-F.part(mu, r) for r in range(len(nu))]
    got = [len(b[k]) if k < len(b) else 0 for k in range(len(nu))]
    if need != got: return None
    out = {}
    for k in range(len(nu)):
        vals = sorted(b[k]) if k < len(b) else []
        lo = F.part(mu, k)
        for i, v in enumerate(vals): out[(k, lo+i)] = v
    return out

def beta_Q_raw(b, lam, mu, nu):
    """Lesion (a): no relabelling -- the raw standard skew part of Q(w)."""
    m = sum(lam); v = F.word_v(mu)
    _, Q = F.PQ_of(F.reading_word(b) + v)
    return {c: t-m for c, t in Q.items() if t > m}

def beta_Q_rdmu(b, lam, mu, nu):
    """Lesion (c): the brief's literal definition, v = rd(u_mu), relabel by the
    row of t in Q(rd(u_mu))."""
    m = sum(lam)
    v = F.reading_word(F.canon(mu))
    _, Qmu = F.PQ_of(v)
    rowof = {t: r+1 for (r, c), t in Qmu.items()}
    _, Q = F.PQ_of(F.reading_word(b) + v)
    return {c: rowof[t-m] for c, t in Q.items() if t > m}

def main():
    tot = 0
    res = {k: 0 for k in ['base','a','b','b2','b3','c','L1_desc','L2_stdtie',
                          'void_elig','void_same','stdslide']}
    for (lam, mu, nu) in triples(7, 4):
        if len(lam) == 0 or len(mu) == 0: continue
        H = F.hypothesis_set(lam, mu, nu, 4)
        if not H: continue
        for b in H:
            tot += 1
            T = F.beta_CM(b, lam, mu, nu)
            target = F.beta_Q(b, lam, mu, nu)
            inner = F.Sigma(T, mu)[0]
            if inner == target: res['base'] += 1
            # ---- tex lesions
            if F.Sigma(T, mu)[0] == beta_Q_raw(b, lam, mu, nu): res['a'] += 1
            if F.Sigma(T, mu, tie_lower=False)[0] == target: res['b'] += 1
            inc = sorted(F.cells(mu), key=lambda rc: (rc[0], rc[1]))
            if F.Sigma(T, mu, order=inc)[0] == target: res['b2'] += 1
            colrow = sorted(F.cells(mu), key=lambda rc: (-rc[1], -rc[0]))
            if F.Sigma(T, mu, order=colrow)[0] == target: res['b3'] += 1
            if inner == beta_Q_rdmu(b, lam, mu, nu): res['c'] += 1
            # ---- the 'void' lesion
            unt = beta_CM_untransposed(b, lam, mu, nu)
            if unt is not None:
                res['void_elig'] += 1
                if unt == T: res['void_same'] += 1
            # ---- replacement lesions
            if F.Sigma(beta_CM_desc(b, lam, mu, nu), mu)[0] == target: res['L1_desc'] += 1
            # L2: lem:C's secondary order -- is std(beta_CM) with ties by
            # decreasing column still the prepend recording?  Test via switching
            # the standard pair.
            Tl = std_tie_desc(T)
            outer = dict(Tl); innr = {}
            for cell in sorted(F.U(mu), key=lambda c: -F.U(mu)[c]):
                vac = F.slide_in(outer, cell); innr[vac] = F.U(mu)[cell]
            want = {c: F.row_in_U(mu, t) for c, t in
                    {c: t for c, t in zip(innr.keys(), innr.values())}.items()}
            if want == target: res['L2_stdtie'] += 1
            # ---- the unproved step of lem:std: std(slide T) == slide(std T)
            okall = True
            cur = dict(T); curS = F.std_skew(T)
            for cell in sorted(F.cells(mu), key=lambda rc: (-rc[0], -rc[1])):
                v1 = F.slide_in(cur, cell); v2 = F.slide_in(curS, cell)
                if v1 != v2: okall = False; break
                if F.std_skew(cur) != curS: okall = False; break
            if okall: res['stdslide'] += 1
    print("N = %d (|nu|<=7, n=4, lam,mu nonempty)" % tot)
    print("  base  bQ == Sigma.bCM                        %d/%d" % (res['base'], tot))
    print("  (a)   bQ with no relabelling                 %d/%d" % (res['a'], tot))
    print("  (b)   Sigma opposite tie rule                %d/%d" % (res['b'], tot))
    print("  (b2)  Sigma increasing u_mu-order            %d/%d" % (res['b2'], tot))
    print("  (b3)  Sigma decreasing column then row       %d/%d" % (res['b3'], tot))
    print("  (c)   bQ with v = rd(u_mu) (brief's literal)  %d/%d" % (res['c'], tot))
    print("  VOID  'bCM untransposed': eligible %d, of which equal to bCM %d"
          % (res['void_elig'], res['void_same']))
    print("  [L1]  bCM rows weakly DECREASING             %d/%d" % (res['L1_desc'], tot))
    print("  [L2]  std ties by decreasing column          %d/%d" % (res['L2_stdtie'], tot))
    print("  GAP   std(slide T) == slide(std T) at every step and vacated cells agree:  %d/%d"
          % (res['stdslide'], tot))

main()
