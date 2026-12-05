"""REVIEW 2026-12-04 c2: K1 fresh harness for nests with ell(alpha)=ELL rows (argv[3]); same code as k1_tworow.py otherwise.
K1:  kappa(P) = hw(revrot(R_ii(P))),  alpha = lambda, l = 2.
Own: partitions, LR enumeration, bracket e_i, hw, revrot, normalisation.  Engine: canonical, migrate_flock, readout.
Usage: python3 -I k1_tworow.py MAXSIZE [MINSIZE]"""
import sys, time
sys.path.insert(0, '/home/clio/projects/proofs/code-1112c2-Q585')
sys.path.insert(0, '/home/clio/projects/proofs/code-1113-Q585-H1')
sys.path.insert(0, '/home/clio/projects/proofs/code-1112-Q585')
from readouts import readout                    # engine readouts (Table 1)
from flock import canonical, migrate_flock      # engine board construction
from commutor import LR as LR_engine            # used ONLY to cross-check my own count

ROWS = 4
def partitions(k, maxlen, mx=None):
    mx = k if mx is None else mx
    if k == 0: yield (); return
    if maxlen == 0: return
    for p in range(min(k, mx), 0, -1):
        for rest in partitions(k-p, maxlen-1, p): yield (p,)+rest

def contains(nu, mu):
    return len(mu) <= len(nu) and all(nu[i] >= mu[i] for i in range(len(mu)))

def word_cells(T):  # rows top (largest r) to bottom, each west->east
    rows = sorted({r for c, r in T}, reverse=True)
    return [(c, r) for r in rows for c in sorted(c for c, rr in T if rr == r)]

def e_op(T, i):
    """bracket rule: an i matches an earlier unmatched i+1; e_i turns the leftmost unmatched i+1 into i."""
    stack = []
    for x in word_cells(T):
        if T[x] == i+1: stack.append(x)
        elif T[x] == i and stack: stack.pop()
    if not stack: return None
    T2 = dict(T); T2[stack[0]] = i; return T2

def hw(T):
    m = max(T.values()) if T else 0
    while True:
        for i in range(1, m):
            T2 = e_op(T, i)
            if T2 is not None: T = T2; break
        else: return T

def is_hw(T): return all(e_op(T, i) is None for i in range(1, (max(T.values()) if T else 0)))
def revrot(T, l): return {(-c, -r): l+1-v for (c, r), v in T.items()}
def norm(T):
    if not T: return ()
    c0 = min(c for c, r in T); r0 = min(r for c, r in T)
    return tuple(sorted(((c-c0, r-r0), v) for (c, r), v in T.items()))

def ssyt_skew(nu, mu, content):
    """all SSYT on nu/mu (French: row 0 bottom/longest; rows weakly incr W->E, columns strictly incr upward)."""
    cells = [(c, r) for r in range(len(nu)) for c in range(mu[r] if r < len(mu) else 0, nu[r])]
    m = len(content); out = []
    def rec(k, T, cnt):
        if k == len(cells): out.append(dict(T)); return
        c, r = cells[k]
        lo = 1
        if (c-1, r) in T: lo = max(lo, T[(c-1, r)])
        if (c, r-1) in T: lo = max(lo, T[(c, r-1)]+1)
        for v in range(lo, m+1):
            if cnt[v-1] < content[v-1]:
                T[(c, r)] = v; cnt[v-1] += 1
                rec(k+1, T, cnt)
                cnt[v-1] -= 1; del T[(c, r)]
    rec(0, {}, [0]*m)
    return out

def LR_tableaux(lam, mu, nu): return [T for T in ssyt_skew(nu, mu, lam) if is_hw(T)]

def build(T, nu):  # P = kappa^{-1}(T): migrate nest B's flock T east from the canonical board
    k0 = max(nu[0], 1)+1; k1 = len(nu)+1
    b = canonical(nu, k0, k1); B = b.nest[1]
    F = {B['pos'][(c, r)]: v for (c, r), v in T.items()}
    migrate_flock(b, 1, F, B['u'], B['w'], 'E')
    return b

maxs = int(sys.argv[1]); mins = int(sys.argv[2]) if len(sys.argv) > 2 else 1
ELL = int(sys.argv[3]) if len(sys.argv) > 3 else 2
st = {}
def bump(k, c=True): st[k] = st.get(k, 0)+int(bool(c))
fails = []; t0 = time.time()
for a_ in range(1, maxs+1):
  for lam in partitions(a_, ELL):
    if len(lam) != ELL: continue
    kind = 'rect' if lam[0] == lam[1] else 'a>b'
    for c_ in range(1, maxs+1):
      if max(a_, c_) < mins: continue
      for mu in partitions(c_, ROWS):
        eng = {tuple(x for x in nu if x): len(bs) for nu, bs in LR_engine(lam, mu, ROWS).items()}
        for nu in partitions(a_+c_, ROWS):
          if not contains(nu, mu): continue
          Ts = LR_tableaux(lam, mu, nu)
          bump('LR count agrees with commutor.LR', len(Ts) == eng.get(nu, 0)); bump('cells n')
          if not Ts: continue
          hs = []
          for T in Ts:
            b = build(T, nu)
            _, Rii = readout(b, 0, 1, 'N'); _, K = readout(b, 0, -1, 'S')
            h = norm(hw(revrot(Rii, ELL)))
            bump('n '+kind); bump('kappa=T '+kind, norm(K) == norm(T))
            ok = h == norm(T); bump('K1 '+kind, ok)
            if not ok: fails.append((lam, mu, nu, T))
            bump('Rii is LR '+kind, is_hw(Rii))
            if kind == 'rect': bump('rect: Rii == revrot(kappa)', norm(Rii) == norm(revrot(K, ELL)))
            hs.append(h)
          if len(Ts) >= 2:
            for i, T in enumerate(Ts):
              bump('ctl n'); bump('ctl other-mosaic hw(revrot Rii) == T', hs[(i+1) % len(Ts)] == norm(T))
for k in sorted(st): print(f'{k}: {st[k]}')
print('fails', fails[:5]); print('%.0fs' % (time.time()-t0))
