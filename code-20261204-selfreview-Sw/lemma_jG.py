"""Lemma jG check (gap 2 of the Sw-coplactic tex): for standard P on mu/nu and standard G on lam/mu, the second component of
vL's X(P,G) (growth grid, vl_fresh.switch_std) equals textbook outward slides of P into G^{-1}(1), G^{-1}(2), ...
(English: hole takes the LARGER of its north and west neighbours inside P). Box 3x5, |P| <= 5, |G| <= 3."""
import sys
import vl_fresh as V
LESION = len(sys.argv) > 1


def outward_slide(P, h):
    P = dict(P); hole = h
    while True:
        r, c = hole
        cand = [x for x in ((r - 1, c), (r, c - 1)) if x in P]
        if not cand:
            return P
        src = max(cand, key=lambda x: P[x])
        P[hole] = P.pop(src); hole = src


n = bad = 0
Pp = V.parts(3, 5)
for nu in Pp:
    for mu in Pp:
        if not V.contains(mu, nu) or not (1 <= V.size(mu) - V.size(nu) <= 5):
            continue
        Ps = V.std_tabs(mu, nu)
        for lam in Pp:
            if not V.contains(lam, mu) or not (1 <= V.size(lam) - V.size(mu) <= 3):
                continue
            for Gc in V.std_tabs(lam, mu):
                G = V.chain_to_tab(Gc)
                for Pc in Ps:
                    P = V.chain_to_tab(Pc)
                    Tp, Sp = V.switch_std(Pc, Gc)
                    want = V.chain_to_tab(Sp)
                    Q = P
                    for k in (range(len(G), 0, -1) if LESION else range(1, len(G) + 1)):
                        (h,) = [x for x in G if G[x] == k]
                        Q = outward_slide(Q, h)
                    n += 1; bad += Q != want
print(f"Lemma jG: {n} (P,G) pairs, mismatches {bad}")
