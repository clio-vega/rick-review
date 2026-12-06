"""DK's commutor Com on anti-standard pairs, typed from the PUBLISHED
Danilov-Koshevoy, Izvestiya 72:4 (2008) 689-716, p.692-694.
Checks (a) DK's own Example 1 (p.693-694) as a gold test vector,
       (b) Lemma 1 (Com is involutory) exhaustively on small ASP --
           this is the lemma whose proof cites [3] section 5.10.
"""
import itertools, sys
from dkarrays import D, U, L, R, star, T, is_D_tight, is_L_tight

def otimes(a, b):
    """(a (x) b)(i,j) = a(i,j) for i<=n, b(i-n,j) for i>n -- juxtaposed along i."""
    return tuple(a) + tuple(b)

def is_R_tight(a):
    return R(a) == a

def shape(a):
    """sh(a) = row sums of D a"""
    d = D(a)
    m = len(d[0])
    return tuple(sum(d[i][j] for i in range(len(d))) for j in range(m))

def Com(a, b):
    n = len(a)
    x = D(star(otimes(a, b)))
    return x[:n], x[n:]

def is_ASP(a, b):
    return is_R_tight(a) and is_L_tight(b) and is_D_tight(otimes(a, b))

# -------------------------------------------------- DK's published Example 1
# display rows = j, display columns = i;  a[i-1][j-1] = a(i,j)
disp_ab = [[0,0,0, 1,2,1],
           [0,0,2, 1,2,0],
           [0,2,1, 3,0,0]]
# DK print their arrays with row j=1 at the BOTTOM: reverse the display rows.
disp_ab = list(reversed(disp_ab))
ab = tuple(tuple(disp_ab[j][i] for j in range(3)) for i in range(6))
a_ex, b_ex = ab[:3], ab[3:]

disp_star = [[0,0,3, 1,2,0],
             [0,2,1, 2,0,0],
             [1,2,1, 0,0,0]]
disp_star = list(reversed(disp_star))
star_ex = tuple(tuple(disp_star[j][i] for j in range(3)) for i in range(6))

disp_cond = [[0,0,1, 1,2,0],
             [0,1,3, 1,0,0],
             [1,3,1, 1,0,0]]
disp_cond = list(reversed(disp_cond))
cond_ex = tuple(tuple(disp_cond[j][i] for j in range(3)) for i in range(6))

print("DK published Example 1, p.693-694")
print("  (a,b) is anti-standard                :", is_ASP(a_ex, b_ex))
print("  sh(a) = (3,2,0)                       :", shape(a_ex), shape(a_ex) == (3,2,0))
print("  sh(b) = (5,4,1)                       :", shape(b_ex), shape(b_ex) == (5,4,1))
print("  sh(a(x)b) = (6,5,4)                   :", shape(ab), shape(ab) == (6,5,4))
print("  *(a(x)b) matches the printed array    :", star(ab) == star_ex)
print("  D(*(a(x)b)) matches the printed array :", D(star(ab)) == cond_ex)
bp, ap = Com(a_ex, b_ex)
print("  Com(a,b) = the printed condensation   :", otimes(bp, ap) == cond_ex)
print("  Com(Com(a,b)) = (a,b)  [Lemma 1]      :", Com(bp, ap) == (a_ex, b_ex))

# ------------------------------------- Lemma 1 exhaustively on small ASP
def all_arrays(n, m, hi):
    for flat in itertools.product(range(hi+1), repeat=n*m):
        yield tuple(tuple(flat[i*m:(i+1)*m]) for i in range(n))

tot = ok = 0
shapes = set()
for (n, hi) in [(2, 3), (3, 2)]:
    arrs = [a for a in all_arrays(n, n, hi)]
    Rt = [a for a in arrs if is_R_tight(a)]
    Lt = [b for b in arrs if is_L_tight(b)]
    for a in Rt:
        for b in Lt:
            if not is_D_tight(otimes(a, b)): continue
            tot += 1
            bp, ap = Com(a, b)
            good = is_ASP(bp, ap) and Com(bp, ap) == (a, b) \
                   and shape(bp) == shape(b) and shape(ap) == shape(a) \
                   and shape(otimes(bp, ap)) == shape(otimes(a, b))
            ok += good
            shapes.add((shape(a), shape(b), shape(otimes(a, b))))
    print("n=%d entries<=%d : %d R-tight, %d L-tight" % (n, hi, len(Rt), len(Lt)))
print("Lemma 1 (Com involutory, shapes swapped) on all ASP: %d/%d  over %d shape triples"
      % (ok, tot, len(shapes)))
