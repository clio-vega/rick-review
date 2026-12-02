"""Fresh harness for Lyra 975 (zig-zag bound). Imports nothing of hers or of my 12-01 code.
Units: max F reported in units of 4a^2, so Lemma 1 predicts sum_{t,u} M_tu and Thm 1 predicts 2k-3.
Drift box: increments x_t, y_u in [-2a, 2a]; we set 2a = 1, so a vertex is x,y in {+-1}^(k-1),
and F/(4a^2) = x^T M y.  The [0,1] range constraint is ignored (it only matters for sharpness)."""
import itertools, sys
from fractions import Fraction
import numpy as np

def F_direct(cycle, p_i, p_j):
    """F = sum_s p_i(s) (p_j(s) - p_j(s+1)), straight from 972 section 1."""
    k = len(cycle)
    return sum(p_i[cycle[s]] * (p_j[cycle[s]] - p_j[cycle[(s + 1) % k]]) for s in range(k))

def M_from_F(cycle):
    """M_tu = F(e_t, e_u) with step marginals p(v) = 1[t < v]  (bilinear form on increments)."""
    k = len(cycle)
    M = np.zeros((k - 1, k - 1), dtype=int)
    for t in range(k - 1):
        p_i = [1 if t < v else 0 for v in range(k)]
        for u in range(k - 1):
            p_j = [1 if u < v else 0 for v in range(k)]
            M[t, u] = F_direct(cycle, p_i, p_j)
    return M

def M_lemma1(cycle, shift=0):
    """Lemma 1 closed form for unimodal cycles; shift=1 is the lesion 1[a_u < t < d_u]."""
    k = len(cycle)
    M = np.zeros((k - 1, k - 1), dtype=int)
    for u in range(k - 1):
        ups = [cycle[s] for s in range(k) if cycle[s] <= u < cycle[(s + 1) % k]]
        downs = [cycle[s] for s in range(k) if cycle[(s + 1) % k] <= u < cycle[s]]
        assert len(ups) == 1 and len(downs) == 1, "not unimodal"
        a_u, d_u = ups[0], downs[0]
        for t in range(k - 1):
            M[t, u] = 1 if (a_u + shift <= t < d_u) and (a_u < t if shift else True) else 0
    return M

_VERT = {}
def vertices(n):
    if n not in _VERT:
        _VERT[n] = np.array(list(itertools.product((-1, 1), repeat=n)), dtype=np.int64)
    return _VERT[n]

def maxF_vertex(M):
    """max over x,y in {+-1}: x^T M y = max_x sum_u |(x^T M)_u|."""
    X = vertices(M.shape[0])
    return int(np.abs(X @ M).sum(axis=1).max())

def zigzag(k):
    return list(range(0, k, 2)) + list(range(k - 1 - ((k - 1) % 2 == 0), 0, -2)) if k > 1 else [0]

def zigzag2(k):  # independent construction: evens ascending, then odds descending
    ev = [v for v in range(k) if v % 2 == 0]
    od = sorted([v for v in range(k) if v % 2 == 1], reverse=True)
    return ev + od

def lyra_case_table(k):
    """d_u - a_u exactly as her Theorem-1 proof states it."""
    out = []
    for u in range(k - 1):
        if u % 2 == 0:
            out.append(1)
        elif u <= k - 3:
            out.append(3)
        else:
            assert u == k - 2 and k % 2 == 1
            out.append(2)
    return out

def du_minus_au(cycle):
    k = len(cycle); r = []
    for u in range(k - 1):
        a_u = [cycle[s] for s in range(k) if cycle[s] <= u < cycle[(s + 1) % k]][0]
        d_u = [cycle[s] for s in range(k) if cycle[(s + 1) % k] <= u < cycle[s]][0]
        r.append(d_u - a_u)
    return r

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)

# ---- C0: F_direct brute force in Fractions over all vertex marginals (independent of M), k<=7
say("C0  direct double brute force from the definition of F (Fractions), units 4a^2")
for k in range(2, 8):
    for name, cyc in (("sorted", list(range(k))), ("zigzag", zigzag2(k))):
        best = None
        for xs in itertools.product((-1, 1), repeat=k - 1):
            p_i = [Fraction(sum(xs[:v])) for v in range(k)]
            for ys in itertools.product((-1, 1), repeat=k - 1):
                p_j = [Fraction(sum(ys[:v])) for v in range(k)]
                f = F_direct(cyc, p_i, p_j)
                best = f if best is None or f > best else best
        pred = k * (k - 1) // 2 if name == "sorted" else 2 * k - 3
        say(f"  k={k} {name:6s} maxF={best} predicted={pred} {'OK' if best == pred else 'FAIL'}")
        assert best == pred

# ---- C1: M from F == Lemma 1 closed form; case table; maxF; lesions.  k=2..20
say("C1  M(F)==Lemma1, case table, vertex max; sorted lesion; shifted-formula lesion")
for k in range(2, 21):
    zz = zigzag2(k)
    Mz = M_from_F(zz); Ms = M_from_F(list(range(k)))
    okL = (Mz == M_lemma1(zz)).all() and (Ms == M_lemma1(list(range(k)))).all()
    okT = du_minus_au(zz) == lyra_case_table(k)
    lesion_fails = not (Mz == M_lemma1(zz, shift=1)).all()
    mz = maxF_vertex(Mz); ms = maxF_vertex(Ms)
    nonneg = (Mz >= 0).all()
    say(f"  k={k:2d} Lemma1={okL} casetable={okT} M>=0={nonneg} zz maxF={mz} (2k-3={2*k-3}) "
        f"F/(k a^2)={Fraction(4*mz,k)} sorted maxF={ms} (k(k-1)/2={k*(k-1)//2}) F/(k a^2)={Fraction(4*ms,k)} "
        f"shift-lesion-fails={lesion_fails}")
    assert okL and okT and nonneg and mz == 2 * k - 3 == Mz.sum() and ms == k * (k - 1) // 2
    assert lesion_fails
    # Q for zig-zag: sum of squared jumps of a 2a-drift judge, max = 16a^2(k-2)+8a^2 when k>=3
    ds = [abs(zz[s] - zz[(s + 1) % k]) for s in range(k)]
    say(f"        zig-zag edge lengths {sorted(ds)}  -> Q/(a^2) bound {sum(4*d*d for d in ds)} vs 16k-24={16*k-24}")

# ---- C2: all cyclic orders, k=2..10 (fix sigma_0=0; reversal pruned for k=10, checked invariant for k<=8)
say("C2  min over ALL cyclic orders of max F (units 4a^2); count minimisers up to rotation+reversal")
def all_cycles(k, prune):
    for perm in itertools.permutations(range(1, k)):
        if prune and k > 2 and perm[0] > perm[-1]:
            continue
        yield (0,) + perm
for k in range(2, 11):
    prune = k >= 9
    cycles = list(all_cycles(k, prune))
    n = k - 1; X = vertices(n)
    vals = []
    B = 2000
    for i in range(0, len(cycles), B):
        chunk = cycles[i:i + B]
        Mstack = np.empty((len(chunk), n, n), dtype=np.int64)
        for j, c in enumerate(chunk):
            # fast M via crossing formula (1): validated against M_from_F below on a sample
            M = np.zeros((n, n), dtype=np.int64)
            for s in range(k):
                v, w = c[s], c[(s + 1) % k]
                if v > w:   # down edge: crosses u in [w, v-1], starts at v -> +1 for t < v
                    M[:v, w:v] += 1
                elif w > v:  # up edge: crosses u in [v, w-1], starts at v -> -1 for t < v
                    M[:v, v:w] -= 1
            Mstack[j] = M
        R = np.abs(np.einsum('xa,bau->bxu', X, Mstack)).sum(axis=2).max(axis=1)
        vals.extend(R.tolist())
    # validate fast-M on a sample
    for c in cycles[:: max(1, len(cycles) // 50)]:
        M = np.zeros((n, n), dtype=np.int64)
        for s in range(k):
            v, w = c[s], c[(s + 1) % k]
            if v > w: M[:v, w:v] += 1
            elif w > v: M[:v, v:w] -= 1
        assert (M == M_from_F(list(c))).all()
    mn = min(vals)
    minimisers = [c for c, v in zip(cycles, vals) if v == mn]
    canon = set()
    for c in minimisers:
        L = list(c); forms = []
        for seq in (L, L[::-1]):
            for r in range(k):
                forms.append(tuple(seq[r:] + seq[:r]))
        canon.add(min(forms))
    zzc = None
    L = zigzag2(k); forms = []
    for seq in (L, L[::-1]):
        for r in range(k): forms.append(tuple(seq[r:] + seq[:r]))
    zzc = min(forms)
    say(f"  k={k:2d} cycles={len(cycles)} pruned={prune} min maxF={mn} (2k-3={2*k-3}) "
        f"#minimisers(up to rot+rev)={len(canon)} is_zigzag={canon == {zzc}}")
    assert mn == 2 * k - 3
    if not prune and k >= 3:
        # reversal invariance of max F (justifies pruning at k=9,10)
        d = dict(zip(cycles, vals))
        assert all(d[c] == d[(0,) + tuple(reversed(c[1:]))] for c in cycles)

say("ALL ASSERTS PASS")
open("zz_check.out", "w").write("\n".join(out) + "\n")
