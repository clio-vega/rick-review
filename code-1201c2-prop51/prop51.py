"""Fresh check of Purbhoo 0705.1184 Prop 5.1 (ii)=(iii) on all KT puzzles of size n (REVIEW 2026-12-01 c2).
(ii)  R_ii : flock on alpha in orientation (E_A,N_A) [value r+1], migrate N = N_A  -> nest B, max first.
(iii) R_iii: flock in orientation (-E_A,-N_A) [value depth], migrate W = +E_A -> nest C, min first.
Lesion L1: orientation (E_A,N_A) migrated E (= E_A) -> C (a legal Table-1 style variant, wrong orientation).
Lesion L2: R_ii of the NEXT mosaic in the same fibre (fibre shift)."""
import sys, json, time
from collections import defaultdict
from puzzles import enumerate_puzzles, side_words
from mosaic import Geo
from migrate import Board, journey, Stuck
n = int(sys.argv[1]); g = Geo(1)
def colheights(A):
    h = defaultdict(int)
    for (c, r) in A: h[c] += 1
    return h
def readout(lab, order_key, value, tgt, vecname):
    B = Board(n, lab, g); A = dict(B.nest[0]); H = colheights(A)
    cells = sorted(A, key=lambda x: order_key(x, H))
    vec = B.frames[0][vecname]; st = {}; land = []
    for x in cells:
        s, c = journey(B, 0, x, vec, st)
        if s != tgt: raise Stuck('landed in nest %d not %d' % (s, tgt))
        land.append((c, value(x, H)))
    final = {s: frozenset(B.nest[s]) for s in range(3)}
    return land, final, st
def key_ii(x, H): return (-x[1], -x[0])                  # top row first, east to west
def val_ii(x, H): return x[1] + 1
def key_iii(x, H): return (H[x[0]] - x[1], -x[0])        # depth 1 first, east to west
def val_iii(x, H): return H[x[0]] - x[1]
t0 = time.time()
P = enumerate_puzzles(n, 1, 1)
fib = defaultdict(list)
for lab in P: fib[side_words(n, lab)].append(lab)
res = dict(n=n, puzzles=len(P), fibres_ge2=sum(1 for v in fib.values() if len(v) >= 2),
           elems_in_fibres_ge2=sum(len(v) for v in fib.values() if len(v) >= 2))
IOTAS = {'id': lambda c, m0, m1: c, 'flip_i': lambda c, m0, m1: (m0 - 1 - c[0], c[1]),
         'flip_j': lambda c, m0, m1: (c[0], m0 - 1 - c[1]) if False else (c[0], m1 - 1 - c[1]),
         'rot180': lambda c, m0, m1: (m0 - 1 - c[0], m1 - 1 - c[1])}
iota_set_ok = {k: 0 for k in IOTAS}
cnt = defaultdict(int); stuck = 0; ties = 0; steps = 0
fails = []
BIGONLY = len(sys.argv) > 2
for bd, labs in fib.items():
    if BIGONLY and len(labs) < 2: continue
    outs = []
    for lab in labs:
        try:
            Lii, Fii, s1 = readout(lab, key_ii, val_ii, 1, 'w')
            Liii, Fiii, s2 = readout(lab, key_iii, val_iii, 2, 'u')
            L1, F1, s3 = readout(lab, key_ii, val_ii, 2, 'u')
        except Stuck as e:
            stuck += 1; fails.append(('stuck', bd, str(e))); continue
        ties += s1.get('ties', 0) + s2.get('ties', 0); steps += s1.get('steps', 0) + s2.get('steps', 0)
        outs.append((lab, Lii, Liii, L1))
    for idx, (lab, Lii, Liii, L1) in enumerate(outs):
        m0 = Board(n, lab, g).frames[0]['m0']; m1 = n - m0
        for k, f in IOTAS.items():
            iota_set_ok[k] += {f(c, m0, m1) for c, _ in Lii} == {c for c, _ in Liii}
        io = lambda c: IOTAS['rot180'](c, m0, m1)
        Tii = {io(c): v for c, v in Lii}; Tiii = dict(Liii); T1 = dict(L1)
        big = len(labs) >= 2
        cnt['all'] += 1; cnt['big'] += big
        eq = Tii == Tiii
        cnt['eq'] += eq; cnt['eq_big'] += eq and big
        if not eq: fails.append(('prop51', bd, idx))
        # order reversal: c_k = iota(b_{m+1-k})
        b = [io(c) for c, _ in Lii]; cs = [c for c, _ in Liii]
        orv = cs == b[::-1]; cnt['OR'] += orv; cnt['OR_big'] += orv and big
        cnt['unrev'] += cs == b
        # lesion L1
        l1 = Tii == T1; cnt['L1_eq'] += l1; cnt['L1_eq_big'] += l1 and big
        cnt['L1_sameshape_big'] += big and set(T1) == set(Tiii)
        # lesion L2: fibre shift
        if big:
            nxt = outs[(idx + 1) % len(outs)]
            Tn = {io(c): v for c, v in nxt[1]}
            cnt['L2_eq'] += Tn == Tiii
        # injectivity of R_ii on fibre
    if len(outs) >= 2:
        tabs = [tuple(sorted((c, v) for c, v in o[1])) for o in outs]
        cnt['fibres_injective'] += len(set(tabs)) == len(tabs)
res.update(counts=dict(cnt), iota_set_ok=iota_set_ok, stuck=stuck, ties=ties, steps=steps, fails=fails[:10],
           secs=round(time.time() - t0, 1))
print(json.dumps(res, indent=1, default=str))
