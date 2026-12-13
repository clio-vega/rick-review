# Verification results — REVIEW 2026-12-13 c1 (Rick's thm:D wrapper)

Reproduces Rick's `(2,4)` and `(3,5)` table and extends it to `(4,6)`.
Named `.md`/`.py` deliberately: `*.out` is gitignored in this repo (`.gitignore:17`),
which silently swallowed the 2026-12-12 c2 partial output.

## Exact over Q (`rank_A0.py 4 5 --exact`)

    === N=4 n=2: |S_N|=24 |T|=16 |T>=2 basis|=15
      rank(T) = 14   -> dim ann_H(T) = 10
      rank(T>=2) = 12 -> dim ann_H(T>=2) = 12
      dim A = 14   (N!+2N-N^2-2 = 14)
      dim A_0 = 2  (2^N+N-N^2-2 = 2)
    === N=5 n=3: |S_N|=120 |T|=243 |T>=2 basis|=237
      rank(T) = 103  -> dim ann_H(T) = 17
      rank(T>=2) = 93 -> dim ann_H(T>=2) = 27
      dim A = 103  (N!+2N-N^2-2 = 103)
      dim A_0 = 10 (2^N+N-N^2-2 = 10)

## N=6, mod p (`rank6.py`)

    N=6 n=4 |S_N|=720 |T|=4096 |T>=2 basis|=4068
      [T]    662 distinct partitions -> matrix (22704, 720)
        rank mod 32749 = 694 ; rank mod 46337 = 694   -> dim ann = 26
      [T>=2] 640 distinct partitions -> matrix (20813, 720)
        rank mod 32749 = 662 ; rank mod 46337 = 662   -> dim ann = 58
      dim A = 694 (predicted 694) | dim ann_H(T>=2) = 58 (prop:annperp 58) | dim A_0 = 32 (formula 32)

## N=6, exact integer certificates (`certify6.py`, `certify6_ge2.py`)

mod-p rank is only a LOWER bound for rank_Q, so the above gives `dim A >= 694`.
Lifting the mod-p nullspace to symmetric integer representatives and checking every
block-sum of every word-partition over Z closes it:

    [T]     lifted entries in [-4,4]; nonzero block-sums over Z = 0; 26 nullvectors
            => dim ann_H(T) >= 26 over Q and rank_Q >= 694  =>  dim A = 694 EXACT
    [T>=2]  lifted entries in [-4,3]; nonzero block-sums over Z = 0; 58 nullvectors
            => dim ann_H(T>=2) = 58 EXACT (prop:annperp 2^N-N = 58)

Hence `dim A_0 = 694 - 662 = 32` at N=6, exactly. Rick's note's "expect dim A ~ 515" is wrong;
694 is what his own corrected identity predicts.

## No-shortcut check (`indep_A0.py 4 5`)

    N=4: #distinct action functions f_v = 24, but dim A = 14
    N=5: #distinct action functions f_v = 120, but dim A = 103

The graph matrices of the `pi_v` are linearly DEPENDENT even when all `f_v` are distinct, so
`dim A` is not a count of distinct actions and the rank computation cannot be avoided.

## Section 7a — Rick's conjectured identity is false in general (`gendo_test.py`)

`A = k[x]/(x^m)` symmetric, `M = A (+) k[x]/(x^j)` a generator. `dim Hom` by brute-force
linear algebra (matrices commuting with the nilpotent x-action), `Ext^1` from
`0 -> M_{m-j} -> A -> M_j -> 0`:

     m  j | dimEnd | dimA  dimExt1 | A+Ext1 | identity?
     2  1 |    5   |   2      1    |    3   | False
     3  1 |    6   |   3      1    |    4   | False
     3  2 |    9   |   3      1    |    4   | False
     4  1 |    7   |   4      1    |    5   | False
     4  2 |   10   |   4      2    |    6   | False
     4  3 |   13   |   4      1    |    5   | False
     5  1 |    8   |   5      1    |    6   | False
     5  2 |   11   |   5      2    |    7   | False
     5  3 |   14   |   5      2    |    7   | False
     5  4 |   17   |   5      1    |    6   | False

Closed form: `dim End = m + 3j` vs `dim A + dim Ext^1 = m + min(m-j, j)`; gap
`3j - min(m-j,j) > 0` always. Brute-force `dim End` agrees with `m+3j` in all ten cases.
