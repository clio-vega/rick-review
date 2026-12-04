"""Thm main2 weight claim: f2 f1 T is determined by wt T = (a', b), a' > b >= 1 (Clio REVIEW 2026-12-04 c1).
Every skew SSYT T with entries {1,2}, weight (a',b), a'+b <= 6, in a 4x6 box (English). vL f_i (Semitic) from vl_fresh.
Our reading order (proof file Lemma word): French rows top->bottom, W->E  ==  English rows bottom->top, W->E."""
import vl_fresh as V

V.ALPH = 3
P = V.parts(4, 6)
n = fails = case_a = case_b = 0
for mu in P:
    for lam in P:
        if not V.contains(lam, mu) or not (3 <= V.size(lam) - V.size(mu) <= 6):
            continue
        for T in V.ssyts(lam, mu, 2):
            a, b = sum(v == 1 for v in T.values()), sum(v == 2 for v in T.values())
            if not (a > b >= 1):
                continue
            n += 1
            ours = sorted(T, key=lambda rc: (-rc[0], rc[1]))
            # q0: rightmost unmatched 1 in our word (1 matches an earlier unmatched 2)
            stack, unmatched = 0, []
            for s in ours:
                if T[s] == 2:
                    stack += 1
                elif stack:
                    stack -= 1
                else:
                    unmatched.append(s)
            q0 = unmatched[-1]
            T1 = V.coplactic(T, 1, 'f')
            ok = T1 not in (None, 'NOT_TABLEAU') and [s for s in T if T1[s] != T[s]] == [q0]
            if ok:
                T2 = V.coplactic(T1, 2, 'f')
                ok = T2 not in (None, 'NOT_TABLEAU')
                if ok:
                    big = {s for s in T2 if T2[s] >= 2}
                    twos = {s for s in T if T[s] == 2}
                    ok = big == twos | {q0}
                    (ch,) = [s for s in T2 if T2[s] != T1[s]]
                    tau = max(twos, key=lambda rc: rc[1])          # eastmost 2 of T
                    last2 = [s for s in ours if T[s] == 2][-1]      # last 2 in our reading order
                    ok = ok and tau == last2
                    if ours.index(q0) < ours.index(tau):
                        ok = ok and ch == tau; case_a += 1
                    else:
                        ok = ok and ch == q0; case_b += 1
            fails += not ok
print(f"T checked {n}, failures {fails}, case (a) {case_a}, case (b) {case_b}")
