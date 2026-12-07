"""Independent check of lem:conf, lem:LR1, lem:LR2 and the internal claims of
LR2's proof, over all (u,a,z) with |u|<=5 and alphabets of size 2,3,4."""
import sys
from itertools import product as iproduct
import fresh as F

def run(maxlen=5, alphabets=(2,3,4)):
    tot = neq = eq = 0
    conf_row = conf_col = conf_mono_r = conf_mono_c = 0
    lr1_ok = 0
    lr2_ok = lr2_dich = 0
    lr2_right = lr2_down = 0
    rows_eq = route_eq = 0
    forcing = forcing_tot = 0
    bad = []
    for s in alphabets:
        us = []
        for L in range(0, maxlen + 1):
            us.extend(iproduct(range(1, s+1), repeat=L))
        for u in us:
            T = F.P_of(u)
            alpha = F.shape_of(T)
            for a in range(1, s+1):
                rroute, rcell, Ta = F.row_insert_route(T, a)
                for z in range(1, s+1):
                    croute, ccell, Tz = F.col_insert_route(T, z)
                    tot += 1
                    # delta = sh(z -> (T<-a))
                    _, h2 = F.col_insert(Ta, z)
                    delta = F.shape_of(F.col_insert(Ta, z)[0])
                    if rcell != ccell:
                        neq += 1
                        want = set(F.cells(alpha)) | {rcell, ccell}
                        if set(F.cells(delta)) == want: lr1_ok += 1
                        else: bad.append(('LR1', u, a, z))
                        continue
                    eq += 1
                    (p, q) = rcell
                    # ---- lem:conf
                    cs = [c for (_, c) in rroute]
                    rs = [r for (r, _) in croute]
                    assert len(cs) == p and len(rs) == q, (u,a,z,rroute,croute,p,q)
                    if all(cs[i] >= cs[i+1] for i in range(len(cs)-1)): conf_mono_r += 1
                    if all(rs[i] >= rs[i+1] for i in range(len(rs)-1)): conf_mono_c += 1
                    if p == 0 or cs[-1] >= q: conf_row += 1
                    else: bad.append(('conf-row', u, a, z))
                    if q == 0 or rs[-1] >= p: conf_col += 1
                    else: bad.append(('conf-col', u, a, z))
                    # ---- lem:LR2
                    if h2 in ((p, q+1), (p+1, q)): lr2_ok += 1
                    else: bad.append(('LR2-shape', u, a, z))
                    y = a if p == 0 else T[p-1][cs[-1]]
                    w = z if q == 0 else T[rs[-1]][q-1]
                    pred = (p, q+1) if y >= w else (p+1, q)
                    if pred == h2: lr2_dich += 1
                    else: bad.append(('LR2-dich', u, a, z, y, w, h2))
                    if h2 == (p, q+1): lr2_right += 1
                    else: lr2_down += 1
                    # ---- internal claims
                    Tzz = Tz
                    if all(Tzz[i] == T[i] for i in range(min(p, len(T), len(Tzz)))): rows_eq += 1
                    else: bad.append(('rows<p', u, a, z))
                    rroute2, _, _ = F.row_insert_route(Tz, a)
                    if [c for (r,c) in rroute2 if r < p] == [c for (r,c) in rroute if r < p]: route_eq += 1
                    else: bad.append(('route<p', u, a, z))
                    if y < w:
                        forcing_tot += 1
                        ap1 = F.part(alpha, p+1)
                        if ap1 == q and (q == 0 or rs[-1] >= p+1): forcing += 1
                        else: bad.append(('forcing', u, a, z, alpha, p, q, ap1, rs))
    print("triples=%d   r!=c: %d   r==c: %d" % (tot, neq, eq))
    print("  lem:LR1                            %d/%d" % (lr1_ok, neq))
    print("  lem:conf row route monotone        %d/%d" % (conf_mono_r, eq))
    print("  lem:conf col route monotone        %d/%d" % (conf_mono_c, eq))
    print("  lem:conf  c_{p-1} >= q             %d/%d" % (conf_row, eq))
    print("  lem:conf  r_{q-1} >= p             %d/%d" % (conf_col, eq))
    print("  lem:LR2 h' in {(p,q+1),(p+1,q)}    %d/%d" % (lr2_ok, eq))
    print("  lem:LR2 dichotomy y>=w <=> right   %d/%d   (right %d, down %d)" % (lr2_dich, eq, lr2_right, lr2_down))
    print("  rows <p of z->T equal those of T   %d/%d" % (rows_eq, eq))
    print("  row route of a agrees on rows <p   %d/%d" % (route_eq, eq))
    print("  case y<w: alpha_{p+1}=q & r>=p+1   %d/%d" % (forcing, forcing_tot))
    if bad: print("  FAILURES (first 8):", bad[:8], " total", len(bad))
    else: print("  no failures")

if __name__ == "__main__":
    run(int(sys.argv[1]) if len(sys.argv)>1 else 5)
