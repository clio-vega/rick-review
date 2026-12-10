"""ITEM 4, REVIEW 2026-12-10.  Independent check of PROVE 303's CASE A.

PROVE 303's main theorem is stated "for every aux mu and EVERY basis vector v of weight mu",
pibar_{u(n,m)}(v) = 0.  Sections 3-7 prove Case B (v = v_mu, l_1 = 1) and Case C (v = v_mu,
l_1 >= 2) -- I checked that arithmetic by hand and it is right.  CASE A (v != v_mu) is
discharged in a single parenthesis citing "PROVE 302 section 8", and:

  * proofs/2026-12-07-anm-lockstep-collapse.md -- the PROVE 302 writeup, cited in PROVE 303
    section 11 AND named in three `file` fields of q77-zero-schur-weyl-dc.json -- IS NOT IN THE
    REPOSITORY, and `git log --all -- '*lockstep-collapse*'` returns nothing.
  * proofs/prove302/verify.py -- the PROVE 302 verifier, cited the same two ways -- is also absent
    (proofs/prove302/ does not exist).
  * PROVE 303 section 8's own verification covers only "each aux v_mu with l_1 >= 2", i.e. Case C.

So Case A is currently unreadable, and on the v != v_mu subspace the Case A claim is LOGICALLY
EQUIVALENT to the section 9.1 corollary there (a(v) = I_1(v), and a(v) = 0 by PROVE 297, so the
content is exactly I_1(v) = 0).  Rather than grade a gap, test the theorem itself.

Engine: Rick's own proofs/scope297/common.py, right action, Convention I, exact over Z.
  pibar_i kills any word with a descent-or-equal at i (act(...,bar=1) drops fixed words).
  u(n,m) reduced word   = w0[1,n-1] . s_n . w0[n+1,N-1] . x     (all barred)  => I_2
  I_1 reduced word      = w0[1,n-1] .       w0[n+1,N-1] . x     (all barred)
  a_{n,m} = I_1 - I_2   (from pi_n = 1 - pibar_n), matching factors() which uses (n, bar=0).
"""
import sys, json, itertools
from collections import defaultdict
sys.path.insert(0, '/tmp/rick-review/proofs/scope297')
from common import w0word, factors, apply, act, wt

def words_u(n, m):
    """u(n,m) factor list, all barred  (=> pibar_{u(n,m)} = I_2)."""
    xw = []
    for j in range(m): xw += list(range(n-1+j, m+j-1, -1))
    return [(i,1) for i in w0word(1,n-1)] + [(n,1)] + \
           [(i,1) for i in w0word(n+1,n+m-1)] + [(i,1) for i in xw]

def words_I1(n, m):
    """same word with the s_n letter deleted => I_1."""
    xw = []
    for j in range(m): xw += list(range(n-1+j, m+j-1, -1))
    return [(i,1) for i in w0word(1,n-1)] + \
           [(i,1) for i in w0word(n+1,n+m-1)] + [(i,1) for i in xw]

def support(n, m):
    return [tuple(int(c) for c in s)
            for s in json.load(open('/tmp/rick-review/proofs/scope297/supp_%d_%d.json' % (n,m)))]

def classify(v, n, m):
    """aux = strictly ascending tail; lockstep = (y, H) tail per lockstep_m.py."""
    L = n-m+1; H = tuple(range(L+1, n+1))
    tail = v[n:]
    for y in H:
        if tail == (y,) + H: return 'lockstep'
    return 'aux' if all(tail[i] < tail[i+1] for i in range(len(tail)-1)) else 'other'

def perms_of_weight(mu, n):
    """all distinct words with letter-multiplicities mu."""
    letters = []
    for c, k in enumerate(mu, 1): letters += [c]*k
    return set(itertools.permutations(letters))

print('### ITEM 4: independent check of PROVE 303 CASE A (v != v_mu)')
print('### engine = Rick proofs/scope297/common.py (his own, unmodified)')
print('### reproduce: python3 case_a.py')
print()
CASES = [(4,3), (5,3), (5,4), (6,3)]
print('  %-7s %-7s %-6s %-9s %-11s %-11s %-11s' %
      ('(n,m)', 'auxmu', 'l1>=2', 'words', 'I2!=0 v!=vmu', 'I1!=0 v!=vmu', 'I2!=0 at vmu'))
grand = defaultdict(int)
for n, m in CASES:
    fsI2 = words_u(n, m); fsI1 = words_I1(n, m)
    sup = support(n, m)
    aux = [v for v in sup if classify(v, n, m) == 'aux']
    L = n-m+1
    naux_l1 = sum(1 for v in aux if v[n] >= 2)
    tot = badI2 = badI1 = badvmu = 0
    wit = []
    for vmu in aux:
        mu = wt(vmu, n)
        for v in perms_of_weight(mu, n):
            r2 = apply({v:1}, fsI2)
            if v == vmu:
                if r2: badvmu += 1; wit.append(('vmu', v, len(r2)))
                continue
            tot += 1
            r1 = apply({v:1}, fsI1)
            if r2: badI2 += 1; wit.append(('I2', v, len(r2)))
            if r1: badI1 += 1; wit.append(('I1', v, len(r1)))
    print('  %-7s %-7d %-6d %-9d %-11d %-11d %-11d' %
          (str((n,m)), len(aux), naux_l1, tot, badI2, badI1, badvmu))
    grand['words'] += tot; grand['badI2'] += badI2
    grand['badI1'] += badI1; grand['badvmu'] += badvmu
    for w in wit[:3]: print('        witness %s' % (w,))
print()
print('  TOTALS over %d (n,m) pairs: %d off-v_mu basis vectors tested' % (len(CASES), grand['words']))
print('    CASE A, I_2(v) = 0 for v != v_mu   : violations %d' % grand['badI2'])
print('    the imported claim I_1(v) = 0      : violations %d' % grand['badI1'])
print('    Cases B+C, I_2(v_mu) = 0           : violations %d' % grand['badvmu'])
