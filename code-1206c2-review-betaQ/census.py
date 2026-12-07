"""Fresh recomputation of the census table of sec:comp."""
import sys
import fresh as F

def triples(maxn, nparts, minsize=0):
    parts = {}
    for s in range(0, maxn + 1):
        parts[s] = F.partitions(s, maxparts=nparts)
    out = []
    for sn in range(minsize, maxn + 1):
        for nu in parts[sn]:
            for sl in range(0, sn + 1):
                for lam in parts[sl]:
                    for mu in parts[sn - sl]:
                        out.append((lam, mu, nu))
    return out

def run(maxn, nparts, label, minsize=0, require_nonempty=False):
    n = nparts
    tot_cells = tot_elts = ok = 0
    cells_c2 = elts_c2 = ok_c2 = 0
    degen_cells = degen_elts = 0
    bad = []
    for (lam, mu, nu) in triples(maxn, nparts, minsize):
        H = F.hypothesis_set(lam, mu, nu, n)
        if not H: continue
        c = F.c_lr(nu, lam, mu)
        assert c == len(H), ("hypothesis set size != c^nu_{lam,mu}", lam, mu, nu, c, len(H))
        isdeg = (len(lam) == 0 or len(mu) == 0)
        if require_nonempty and isdeg:
            degen_cells += 1; degen_elts += len(H); continue
        tot_cells += 1; tot_elts += len(H)
        if isdeg: degen_cells += 1; degen_elts += len(H)
        if c >= 2: cells_c2 += 1; elts_c2 += len(H)
        for b in H:
            T = F.beta_CM(b, lam, mu, nu)
            lhs = F.beta_Q(b, lam, mu, nu)
            inner, outer = F.Sigma(T, mu)
            if lhs == inner: ok += 1; ok_c2 += (1 if c >= 2 else 0)
            else: bad.append((lam, mu, nu, b))
    print("%-34s cells=%d  cells(c>=2)=%d  elements=%d  bQ==Sigma.bCM: %d/%d   [c>=2: %d/%d]"
          % (label, tot_cells, cells_c2, tot_elts, ok, tot_elts, ok_c2, elts_c2))
    print("%-34s   of which degenerate (lam=0 or mu=0): cells=%d elements=%d"
          % ("", degen_cells, degen_elts))
    if bad: print("   FAILURES:", bad[:6], "total", len(bad))
    return tot_cells, tot_elts, ok

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "a"):
        run(7, 4, "|nu|<=7, n=4 (full)")
        run(7, 4, "|nu|<=7, n=4, lam,mu nonempty", require_nonempty=True)
    if which in ("all", "b"):
        run(8, 4, "|nu|=8, n=4", minsize=8)
    if which in ("all", "c"):
        run(6, 6, "|nu|<=6, n=6 (full)")
