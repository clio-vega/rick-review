"""Fresh independent check of Rick's Q77 Theorem 1 (N = n+m, 3 <= m <= n): A != B.
Clio, REVIEW 2026-12-07.  Written from the DEFINITIONS in peers/rick/proofs/
2026-11-14-q77-N-ge-n+3.pdf (sections 1, A1, A2, A3, B3), not from his scripts.

Conventions (his section 1): H = H_N(0) acts on the RIGHT on V^{tensor N}, dim V = n,
by  v_w . pi_i = v_{w s_i} if w_i < w_{i+1} (ascent), else v_w;  pibar_i = 1 - pi_i.
So  v_w . pibar_i = v_w - v_{w s_i}  at an ascent, and 0 otherwise.

Witness   a_{n,m} = P . pi_n . Q . pibar_x   with
  P = pibar_{w0[1,n-1]},  Q = pibar_{w0[n+1,N-1]},
  x reduced word R_0 R_1 ... R_{m-1},  R_j = (n-1+j, n-2+j, ..., m+j), left to right.
  L = n-m+1,  H = [L+1, n]  (|H| = m-1),  lows = 1..L.
  s_y = 1 2 ... n . y . (L+1)...n        (weight mu_y)
  u_y = (L+1)...n . y . 1 2 ... n

Checks
  C0  pibar_i idempotent; pibar_{w0(J)} independent of the reduced word chosen
  C1  (A1) <v_{s_y} . a, u_y> = (-1)^{mL-1}   for every y in H
  C2  (Lemma 4) Supp(a) on words 12..n.t is exactly {t increasing} u {t = y.H, y in H}
  C3  (Lemma 6) in the simultaneous-move orbit O of (s_y, s_{y'}), the only pair with
      first coordinate u_y is (u_y, u_{y'}), and the only one with second coord u_{y'}
      is (u_y, u_{y'});  for every ordered y != y' in H
  C4  negative control: the same fibre test with y' a LOW letter (y' not in H) must FAIL
  C5  (A3) the functional lam = delta_{(0,u_y)} - delta_{(1,u_{y'})} kills every spanning
      vector of X = (v_{s_y}, v_{s_{y'}}).H but not (z_y, 0)  =>  a.1_{mu_y} not in A
Usage: python3 q77_fresh.py
"""
import sys
from collections import deque
from itertools import product

sys.setrecursionlimit(10000)


# ---------- the 0-Hecke action on words ----------

def pi(w, i):
    """v_w . pi_i  (i is 1-indexed in 1..N-1); returns a single word."""
    if w[i - 1] < w[i]:
        return w[:i - 1] + (w[i], w[i - 1]) + w[i + 1:]
    return w


def act_pibar(vec, i):
    """vec . pibar_i  where vec is a dict word -> coeff."""
    out = {}
    for w, c in vec.items():
        if w[i - 1] < w[i]:
            ws = w[:i - 1] + (w[i], w[i - 1]) + w[i + 1:]
            out[w] = out.get(w, 0) + c
            out[ws] = out.get(ws, 0) - c
        # else: v_w . pibar_i = 0, contribute nothing
    return {w: c for w, c in out.items() if c != 0}


def act_pi(vec, i):
    out = {}
    for w, c in vec.items():
        ws = pi(w, i)
        out[ws] = out.get(ws, 0) + c
    return {w: c for w, c in out.items() if c != 0}


def w0_word(a, b):
    """a reduced word for the longest element of the parabolic on generators s_a..s_b."""
    return [j for k in range(a, b + 1) for j in range(k, a - 1, -1)]


def w0_word_alt(a, b):
    """a DIFFERENT reduced word for the same longest element (ascending runs)."""
    return [j for k in range(b, a - 1, -1) for j in range(k, b + 1)]


def apply_word(vec, word, bar=True):
    for i in word:
        vec = act_pibar(vec, i) if bar else act_pi(vec, i)
    return vec


def x_word(n, m):
    N = n + m
    out = []
    for j in range(m):
        out.extend(range(n - 1 + j, m + j - 1, -1))   # n-1+j down to m+j
    assert all(1 <= i <= N - 1 for i in out), out
    return out


def apply_a(vec, n, m, Pw=None, Qw=None):
    """vec . a_{n,m}"""
    N = n + m
    vec = apply_word(vec, w0_word(1, n - 1) if Pw is None else Pw)
    vec = act_pi(vec, n)
    vec = apply_word(vec, w0_word(n + 1, N - 1) if Qw is None else Qw)
    vec = apply_word(vec, x_word(n, m))
    return vec


# ---------- the distinguished words ----------

def setup(n, m):
    N, L = n + m, n - m + 1
    Hs = list(range(L + 1, n + 1))
    lows = list(range(1, L + 1))
    return N, L, Hs, lows


def word_s(y, n, m):
    N, L, Hs, lows = setup(n, m)
    w = tuple(range(1, n + 1)) + (y,) + tuple(range(L + 1, n + 1))
    assert len(w) == N
    return w


def word_u(y, n, m):
    N, L, Hs, lows = setup(n, m)
    w = tuple(range(L + 1, n + 1)) + (y,) + tuple(range(1, n + 1))
    assert len(w) == N
    return w


# ---------- checks ----------

def check_C0(n, m):
    """pibar_i idempotent, and pibar_{w0(J)} reduced-word independent."""
    N = n + m
    # idempotence on every basis word of a small slice
    bad = 0
    for w in product(range(1, n + 1), repeat=min(N, 5)):
        for i in range(1, len(w)):
            v1 = act_pibar({w: 1}, i)
            v2 = act_pibar(v1, i)
            if v1 != v2:
                bad += 1
    # reduced-word independence of P and Q on a sample of words
    diff = 0
    sample = [word_s(y, n, m) for y in setup(n, m)[2]]
    sample += [word_u(y, n, m) for y in setup(n, m)[2]]
    for w in sample:
        for (a, b) in [(1, n - 1), (n + 1, N - 1)]:
            if b < a:
                continue
            if apply_word({w: 1}, w0_word(a, b)) != apply_word({w: 1}, w0_word_alt(a, b)):
                diff += 1
    return bad, diff


def check_C1(n, m):
    """A1 sign."""
    N, L, Hs, lows = setup(n, m)
    want = (-1) ** (m * L - 1)
    rows = []
    for y in Hs:
        z = apply_a({word_s(y, n, m): 1}, n, m)
        got = z.get(word_u(y, n, m), 0)
        rows.append((y, got, got == want))
    return want, rows


def check_C2(n, m):
    """Lemma 4 support: enumerate all t in [n]^m with prefix 12..n."""
    N, L, Hs, lows = setup(n, m)
    pref = tuple(range(1, n + 1))
    predicted, found = set(), set()
    for t in product(range(1, n + 1), repeat=m):
        if all(t[k] < t[k + 1] for k in range(m - 1)):
            predicted.add(t)                               # type (T)
        if t[0] in Hs and list(t[1:]) == Hs:
            predicted.add(t)                               # type (Y): t = y . H
    for t in product(range(1, n + 1), repeat=m):
        if apply_a({pref + t: 1}, n, m):
            found.add(t)
    return predicted, found


def orbit_pairs(p0, N, cap=4_000_000):
    """orbit of a pair of words under simultaneous pi_i, i = 1..N-1."""
    seen = {p0}
    dq = deque([p0])
    while dq:
        W, Wp = dq.popleft()
        for i in range(1, N):
            q = (pi(W, i), pi(Wp, i))
            if q not in seen:
                if len(seen) >= cap:
                    return seen, False
                seen.add(q)
                dq.append(q)
    return seen, True


def check_C3_C4_C5(n, m):
    """Lemma 6 fibres + the lam functional + negative control with y' a low letter."""
    N, L, Hs, lows = setup(n, m)
    res = []
    for y in Hs:
        zy = apply_a({word_s(y, n, m): 1}, n, m)
        coef = zy.get(word_u(y, n, m), 0)
        for yp in Hs + lows:
            if yp == y:
                continue
            in_H = yp in Hs
            O, complete = orbit_pairs((word_s(y, n, m), word_s(yp, n, m)), N)
            uy, uyp = word_u(y, n, m), word_u(yp, n, m)
            fib1 = [q for q in O if q[0] == uy]
            fib2 = [q for q in O if q[1] == uyp]
            ok1 = fib1 == [(uy, uyp)]
            ok2 = fib2 == [(uy, uyp)]
            # C5: lam kills every spanning vector e_{(0,W)} + e_{(1,W')} of X
            lam_kills_X = all((q[0] == uy) == (q[1] == uyp) for q in O)
            res.append(dict(y=y, yp=yp, in_H=in_H, orbit=len(O), complete=complete,
                            fib1=len(fib1), fib2=len(fib2), ok=ok1 and ok2,
                            lam_kills_X=lam_kills_X, lam_on_z=coef))
    return res


def report(n, m):
    N, L, Hs, lows = setup(n, m)
    print(f"\n=== (n,m) = ({n},{m})   N={N}  L={L}  H={Hs}  |H|={len(Hs)}  "
          f"2m-4={2*m-4}  l(x)={len(x_word(n,m))} (predicted {m*(n-m)}) ===")
    bad, diff = check_C0(n, m)
    print(f"C0 idempotence violations={bad}  reduced-word disagreements={diff}")
    want, rows = check_C1(n, m)
    allok = all(r[2] for r in rows)
    print(f"C1 <v_sy.a, u_y>: predicted (-1)^(mL-1) = {want:+d}; "
          f"got {[r[1] for r in rows]} for y in {Hs} -> {'PASS' if allok else 'FAIL'}")
    pred, found = check_C2(n, m)
    # Lemma 4 is an UPPER BOUND on the support ("if v_w.a != 0 then ..."), not an equality.
    ys = {(y,) + tuple(Hs) for y in Hs}
    print(f"C2 Lemma 4 upper bound: Supp on 12..n.t has {len(found)} words, all inside the "
          f"{len(pred)} allowed (T)u(Y) words: {'PASS' if found <= pred else 'FAIL extra=' + str(sorted(found-pred))}"
          f"; all {len(ys)} (Y)-words y.H present: {'yes' if ys <= found else 'NO ' + str(sorted(ys-found))}")
    rows = check_C3_C4_C5(n, m)
    nH = [r for r in rows if r['in_H']]
    nL = [r for r in rows if not r['in_H']]
    if not nH:
        print(f"C3 Lemma 6, y' in H : NO ordered pair y != y' exists in H (|H| = m-1 = {len(Hs)}).")
        print(f"C5 lam                : CANNOT BE FORMED -- step A3 needs a partner y' in H\\{{y}}. "
              f"No non-membership certificate at m={m}; the 2m-4 = {2*m-4} bound is vacuous here.")
    else:
        print(f"C3 Lemma 6, y' in H : {sum(r['ok'] for r in nH)}/{len(nH)} pass; "
              f"orbits {min(r['orbit'] for r in nH)}..{max(r['orbit'] for r in nH)}; "
              f"all orbits complete={all(r['complete'] for r in nH)}")
        print(f"C5 lam kills X      : {sum(r['lam_kills_X'] for r in nH)}/{len(nH)}; "
              f"lam(z_y,0) = {sorted(set(r['lam_on_z'] for r in nH))} (nonzero in any field) "
              f"-> a.1_mu_y NOT in A")
    if nL:
        print(f"C4 negative control (y' a LOW letter, y' not in H): "
              f"{sum(not r['ok'] for r in nL)}/{len(nL)} FAIL as predicted; "
              f"fibre-1 sizes {sorted(set(r['fib1'] for r in nL))}")
    else:
        print("C4 negative control: no low letters available (L=0)")


if __name__ == "__main__":
    import sys as _s
    which = _s.argv[1] if len(_s.argv) > 1 else 'his'
    sets = {'his':   [(3, 3), (4, 3), (4, 4), (5, 3), (5, 4), (5, 5), (6, 3)],
            'fresh': [(6, 4), (7, 3), (6, 5)],
            'm2':    [(4, 2), (5, 2), (6, 2)],
            'f73':   [(7, 3)],
            'f64':   [(6, 4)]}
    for (n, m) in sets[which]:
        report(n, m)
