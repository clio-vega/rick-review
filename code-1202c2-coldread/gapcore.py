"""Item 2: word-level core of Lemma gap (2026-12-01c2-Q585-Sw-contested.tex l.83-97), brute force over {1,2}-words.
Matching (c1 convention): a 1 matches an earlier unmatched 2. U(w) = positions of unmatched 1s.
Hypotheses: w has a 2 at t; w' = w minus position t; q = max U(w) (exists); the word w'[q->2] has its 2 at q matched.
Claims: (ins) U(w) = U(w') minus {first element of U(w') after t};  (gap) max U(w') != q.
Lesion: drop the matched-at-q hypothesis -> (gap) must fail somewhere."""
import itertools
def match(w):          # w: list of (pos,val); returns (unmatched 1 positions, set of matched 2 positions)
    st=[]; U=[]; M2=set()
    for p,v in w:
        if v==2: st.append(p)
        elif st: M2.add(st.pop())
        else: U.append(p)
    return U, M2
ok_ins=ok_gap=n=les_n=les_fail=0
for L in range(1,13):
    for vals in itertools.product((1,2),repeat=L):
        w=list(enumerate(vals)); U,_=match(w)
        if not U: continue
        q=U[-1]
        for t,v in w:
            if v!=2: continue
            wp=[x for x in w if x[0]!=t]; Up,_=match(wp)
            after=[u for u in Up if u>t]
            ins = set(U)==(set(Up)-({after[0]} if after else set()))
            ok_ins+=ins
            wq=[(p,2 if p==q else v_) for p,v_ in wp]; _,M2=match(wq)
            les_n+=1; les_fail+= (max(Up)==q)
            if q in M2:
                n+=1; ok_gap+= max(Up)!=q
print('ins',ok_ins,'/',les_n,' gap',ok_gap,'/',n,'  lesion(no matched-at-q hyp): max U(w\')==q in',les_fail,'/',les_n)
