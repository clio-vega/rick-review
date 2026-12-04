"""Fresh harness for [LS] from van Leeuwen math/9908099 definitions (Clio, REVIEW 2026-12-04 c1).
English convention: cell (r, c), r = row index downward, c = column. Partitions are tuples of row lengths.
"""
import itertools, sys

ROWS, COLS = 3, 5
ALPH = 4


def parts(rows, cols):
    def rec(r, mx):
        if r == rows:
            yield ()
            return
        for x in range(mx, -1, -1):
            for rest in rec(r + 1, x):
                yield (x,) + rest
    return list(rec(0, cols))


def cells(lam, mu):
    return [(r, c) for r in range(len(lam)) for c in range(mu[r], lam[r])]


def size(l):
    return sum(l)


def contains(lam, mu):
    return all(a >= b for a, b in zip(lam, mu))


def add(lam, cell):
    l = list(lam); l[cell[0]] += 1; return tuple(l)


def is_part(l):
    return all(l[i] >= l[i + 1] for i in range(len(l) - 1)) and all(x >= 0 for x in l)


def between(k, k2):
    """all partitions strictly between k and k2 when |k2/k| = 2"""
    out = []
    for cell in cells(k2, k):
        m = add(k, cell)
        if is_part(m) and contains(k2, m):
            out.append(m)
    return out


def switch_std(S, T):
    """vL Def 2.2.1: S chain nu..mu, T chain mu..lam (lists of partitions). Returns (T', S')."""
    l, n = len(S) - 1, len(T) - 1
    G = {}
    for i in range(l + 1):
        G[i, 0] = S[i]
    for j in range(n + 1):
        G[l, j] = T[j]
    for i in range(l - 1, -1, -1):
        for j in range(n):
            a, b, c = G[i, j], G[i + 1, j], G[i + 1, j + 1]
            mids = between(a, c)
            assert b in mids
            other = [m for m in mids if m != b]
            G[i, j + 1] = other[0] if other else b   # domino: forced equal
    Tp = [G[0, j] for j in range(n + 1)]
    Sp = [G[i, n] for i in range(l + 1)]
    return Tp, Sp


def std(T, inner):
    """T: dict cell->entry. chain from inner, squares by (entry, column) (vL lrr2:53-58)."""
    order = sorted(T, key=lambda rc: (T[rc], rc[1]))
    ch = [inner]
    for cell in order:
        ch.append(add(ch[-1], cell))
        assert is_part(ch[-1])
    return ch


def weight(T):
    return tuple(sum(1 for v in T.values() if v == x) for x in range(1, ALPH + 1))


def destd(chain, wt):
    """semistandard tableau with standardisation chain and weight wt, or None if incompatible"""
    labels = [x for x in range(1, ALPH + 1) for _ in range(wt[x - 1])]
    T = {}
    for k in range(1, len(chain)):
        (cell,) = [c for c in cells(chain[k], chain[k - 1])]
        T[cell] = labels[k - 1]
    if not is_ssyt(T):
        return None
    if std(T, chain[0]) != chain:
        return None
    return T


def is_ssyt(T):
    for (r, c), v in T.items():
        if (r, c + 1) in T and T[r, c + 1] < v:
            return False
        if (r + 1, c) in T and T[r + 1, c] <= v:
            return False
    return True


def X(T1, in1, T2, in2):
    """vL Def 2.2.4 for semistandard T1 on in2/in1... : T1 inner (shape mu/nu, nu=in1), T2 outer (lam/mu, mu=in2)."""
    S1, S2 = std(T1, in1), std(T2, in2)
    Tp, Sp = switch_std(S1, S2)
    A = destd(Tp, weight(T2))
    B = destd(Sp, weight(T1))
    assert A is not None and B is not None, "compatibility (vL 2.2.3) failed?!"
    return A, B, Tp[-1]   # T2' on mu'/nu, T1' on lam/mu', mu'


def semitic(T):
    return sorted(T, key=lambda rc: (rc[0], -rc[1]))


def lesion_order(T):
    return sorted(T, key=lambda rc: (rc[0], rc[1]))


def coplactic(T, i, op, order=semitic):
    """vL Def 3.1.1 on the word in the given reading order. op 'f': i -> i+1 ; 'e': i+1 -> i. Returns tableau or None."""
    sq = order(T)
    w = [T[s] for s in sq]

    def anti(u):   # every suffix has #(i+1) >= #i
        bal = 0
        for x in reversed(u):
            bal += (x == i + 1) - (x == i)
            if bal < 0:
                return False
        return True

    def dom(v):    # every prefix has #i >= #(i+1)
        bal = 0
        for x in v:
            bal += (x == i) - (x == i + 1)
            if bal < 0:
                return False
        return True
    src, dst = (i, i + 1) if op == 'f' else (i + 1, i)
    hits = []
    for p, x in enumerate(w):
        if x != src:
            continue
        if op == 'f':
            ok = anti(w[:p]) and dom(w[p + 1:])
        else:  # w = u i v is f-preimage of u (i+1) v
            ok = anti(w[:p]) and dom(w[p + 1:])
        if ok:
            hits.append(p)
    if not hits:
        return None
    assert len(hits) == 1
    U = dict(T); U[sq[hits[0]]] = dst
    if not is_ssyt(U):
        return 'NOT_TABLEAU'
    return U


def ssyts(lam, mu, alph):
    cs = cells(lam, mu)
    cs.sort(key=lambda rc: (rc[0], rc[1]))
    out = []

    def rec(k, T):
        if k == len(cs):
            out.append(dict(T)); return
        r, c = cs[k]
        lo = 1
        if (r, c - 1) in T: lo = max(lo, T[r, c - 1])
        if (r - 1, c) in T: lo = max(lo, T[r - 1, c] + 1)
        for v in range(lo, alph + 1):
            T[r, c] = v; rec(k + 1, T); del T[r, c]
    rec(0, {})
    return out


def std_tabs(lam, mu):
    """all standard chains mu -> lam"""
    if lam == mu:
        return [[mu]]
    out = []
    for cell in cells(lam, mu):
        m = add(mu, cell)
        if is_part(m) and contains(lam, m):
            for rest in std_tabs(lam, m):
                out.append([mu] + rest)
    return out


def chain_to_tab(ch):
    return {c: k for k in range(1, len(ch)) for c in cells(ch[k], ch[k - 1])}


def main():
    P = parts(ROWS, COLS)
    stats = dict(P1=0, P1def=0, P1fail=0, P2=0, P2fail=0, L=0, Lfail=0, notab=0, triples=0, U=0)
    for nu in P:
        for mu in P:
            if not contains(mu, nu) or not (1 <= size(mu) - size(nu) <= 5):
                continue
            Us = ssyts(mu, nu, ALPH)
            for lam in P:
                if not contains(lam, mu) or not (1 <= size(lam) - size(mu) <= 3):
                    continue
                Gs = [chain_to_tab(ch) for ch in std_tabs(lam, mu)]
                for G in Gs:
                    stats['triples'] += 1
                    for U in Us:
                        stats['U'] += 1
                        Gp, Up, mup = X(U, nu, G, mu)   # X(U,G) = (G', U'); Up on lam/mup
                        for i in range(1, ALPH):
                            for op in 'fe':
                                # P1: inner
                                cU, cUp = coplactic(U, i, op), coplactic(Up, i, op)
                                if 'NOT_TABLEAU' in (cU, cUp):
                                    stats['notab'] += 1
                                stats['P1'] += 1
                                ok = (cU is None) == (cUp is None)
                                if ok and cU is not None:
                                    stats['P1def'] += 1
                                    Gp2, Up2, _ = X(cU, nu, G, mu)
                                    ok = (Gp2 == Gp and Up2 == cUp)
                                stats['P1fail'] += not ok
                                # P2: vL 3.3.1 as printed, S = U (inner), T = G viewed as a semistandard tableau
                                cG, cGp = coplactic(G, i, op), coplactic(Gp, i, op)
                                stats['P2'] += 1
                                ok2 = (cG is None) == (cGp is None)
                                if ok2 and cG is not None and cG != 'NOT_TABLEAU':
                                    A, B, _ = X(U, nu, cG, mu)
                                    ok2 = (A == cGp and B == Up)
                                stats['P2fail'] += not ok2
                                # lesion: invalid reading order
                                lU, lUp = coplactic(U, i, op, lesion_order), coplactic(Up, i, op, lesion_order)
                                if 'NOT_TABLEAU' in (lU, lUp):
                                    stats['L'] += 1; stats['Lfail'] += 1; continue
                                okl = (lU is None) == (lUp is None)
                                if okl and lU is not None:
                                    Gp3, Up3, _ = X(lU, nu, G, mu)
                                    okl = Up3 == lUp
                                stats['L'] += 1; stats['Lfail'] += not okl
    print(stats)


if __name__ == '__main__':
    main()
