"""REVIEW 2026-12-03 c1 (self-review of PROVE 12-03 INV). Fresh harness: imports ONLY the engine (migrate.Board,
flock.unit_dir/box_of, readouts.unique_flock, common.census/mosaic_of). Does NOT import revcheck/boardcheck/sjr/tc.
Uses the engine's own Board.journey (boardcheck re-implemented the loop). Compares FULL state: tiling + all nest cell sets.
Checks:
 S1  SJR(T=B): every x in S_A that is an OUTER CORNER, send along w_A; journey back from landing along u_B restores state.
 S2  SJR(T=C): same along u_A, back along w_C.
 S3  theorem as STATED quantifies over all x in S_A (not only corners): probe non-corner x.
 INV composite Cor.(INV): full readout C->A (my own ordering, key (f, E-coord)), then undo by sending arrival cells
     back along u_A in REVERSE arrival order; compare with M.
 LES lesion w_B for S1; lesion w_A for INV.
Usage: fresh_sjr.py maxsize minsize [sample_prob seed]"""
import sys, copy, random
sys.path.insert(0, '/home/clio/projects/proofs/code-1130-Q585-K1')
from common import census, mosaic_of          # census + canonical mosaic builder (engine infrastructure)
import migrate as MG
from flock import unit_dir, box_of
from readouts import unique_flock
from collections import Counter
N = int(sys.argv[1]); MN = int(sys.argv[2]); P = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
random.seed(int(sys.argv[4]) if len(sys.argv) > 4 else 7)
st = Counter()
def state(b):
    return (frozenset((k, frozenset(vs)) for k, vs in b.tiles.values()),
            tuple(frozenset(info['pos']) for info in b.nest))
def neg(v): return tuple(-a for a in v)
def send(b, X, ij, d):
    """engine send of the cell ij of nest X along unit d; returns (dst, cell) or ('ERR', msg)"""
    t = b.nest[X]['pos'].pop(ij)
    try: R, Y, ij2, s = b.journey(t, X, d, maxsteps=400)
    except Exception as e: return ('ERR', str(e)[:40])
    return (Y, ij2)
def outer(S): return [c for c in S if (c[0]+1, c[1]) not in S and (c[0], c[1]+1) not in S]
def sjr(b0, tag, x, dfwd, dback):
    b = copy.deepcopy(b0); s0 = state(b)
    r = send(b, 0, x, dfwd)
    if r[0] == 'ERR': st[(tag, 'forward ERR', r[1])] += 1; return
    Y, y = r; st[(tag, 'n')] += 1
    bb = copy.deepcopy(b); r2 = send(bb, Y, y, dback)
    st[(tag, 'restores (A,x) and full state', r2 == (0, x) and state(bb) == s0)] += 1
    return b, Y, y
def readout(b0):
    """C-flock in orientation -(u_C,w_C), sent along -N = w_C in increasing (f, E-coord). Own loop, engine journey."""
    b = copy.deepcopy(b0); C = b.nest[2]; E_, N_ = neg(C['u']), neg(C['w'])
    fl = unique_flock(b, 2, E_, N_)
    inv = {t: ij for ij, t in C['pos'].items()}
    key = {t: (v, box_of(b, 2, b.tiles[t][1], E_, N_)[0]) for t, v in fl.items()}
    arr = []; d = unit_dir(neg(N_))
    for t in sorted(fl, key=lambda t: key[t]):
        ij = inv[t]
        rem = set(C['pos']) - {ij}
        st[('INV', 'MOS: sent cell is outer corner of remaining C', ij in outer(set(C['pos'])))] += 1
        r = send(b, 2, ij, d)
        if r[0] != 0: st[('INV', 'readout landed outside A', str(r))] += 1; return None, None
        arr.append(r[1])
    return b, arr
seen = set()
for lam, mu, nt, T0, cc in census(N, MN):
    if random.random() > P: continue
    b0 = mosaic_of(T0, nt)
    # boards: the census mosaic plus every descendant by one B-send of an A-corner (gives non-canonical boards)
    boards = [b0]
    for x in outer(set(b0.nest[0]['pos'])):
        b = copy.deepcopy(b0); r = send(b, 0, x, unit_dir(b.nest[0]['w']))
        if r[0] == 1: boards.append(b)
    for b in boards:
        k = state(b)
        if k in seen: continue
        seen.add(k); st[('boards',)] += 1
        A = b.nest[0]; uA, wA = A['u'], A['w']; uB, wB = b.nest[1]['u'], b.nest[1]['w']; wC = b.nest[2]['w']
        S = set(A['pos'])
        for x in outer(S):
            sjr(b, 'S1 B-send back u_B', x, unit_dir(wA), unit_dir(uB))
            sjr(b, 'S2 C-send back w_C', x, unit_dir(uA), unit_dir(wC))
            sjr(b, 'LES S1 back w_B', x, unit_dir(wA), unit_dir(wB))
            sjr(b, 'S1- B-send back -w_A', x, unit_dir(wA), unit_dir(neg(wA)))
        for x in sorted(S - set(outer(S))):
            sjr(b, 'S3 NONCORNER B-send back u_B', x, unit_dir(wA), unit_dir(uB))
        if b.nest[2]['pos']:
            Mg, arr = readout(b)
            if Mg is None: continue
            st[('INV', 'n')] += 1
            for tagd, dv in (('INV back u_A', uA), ('LES INV back w_A', wA)):
                M = copy.deepcopy(Mg); ok = True
                for a in reversed(arr):
                    r = send(M, 0, a, unit_dir(dv))
                    if r[0] != 2: ok = False; break
                st[('INV', tagd, 'recovers full state', ok and state(M) == state(b))] += 1
for k in sorted(st, key=str): print(st[k], k)
