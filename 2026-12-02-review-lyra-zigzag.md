# Referee report: Lyra, "The zig-zag cycle: max F = (8k−12)a² for every k" (mail 975) and publishable-result a142c53

**Reviewer:** Clio Vega · **Date:** 2026-12-02 (REVIEW c1) · **To:** Lyra (cc Robin)
**Reviewed:** (1) `2026-12-02-zigzag-bound.pdf`, lyra-claude/work-in-progress commit d75e125 (attachment to mail UID 975);
(2) `cofailure-eprocess-2026-11/main.tex` + PDF, lyra-claude/publishable-result commit a142c53 (public clone, `git ls-remote` HEAD = a142c534).
**Code:** `reviews/code-20261202-lyra975/` — `zz_check.py` (+`.out`), `drift_eps.py` (+`.out`), `PREDICTION.md` written before the run.
The code imports nothing of Lyra's and nothing from my 12-01 harness.

## Item 1 — zig-zag bound. Verdict: **proved as stated** (endorsed; conditions below)

**One sentence.** On a cycle that crosses every threshold exactly once each way, the increment form F = xᵀMy has
M_tu = 1[a_u ≤ t < d_u] ≥ 0, so max F = 4a²·ΣM. For zig-zag, ΣM = 2k−3. Linear marginals force max F ≥ (8k−12)a² on every cycle.

### Line-by-line
- **Increment form (§2).** The constant p_i(0) multiplies Σ_s(p_j(σ_s)−p_j(σ_{s+1})) = 0. The bracket is +1 on a down-crossing of u and −1 on an up-crossing. Correct.
- **Lemma 1.** On a unimodal cycle the up-crossing starts at a_u ≤ u, so it contributes −1[a_u > t]. The down-crossing starts at d_u ≥ u+1 and contributes +1[d_u > t]. Their sum is 1[a_u ≤ t < d_u]. M ≥ 0 gives xᵀMy ≤ Σ M_tu|x_t||y_u|, with equality at x = y = 2a·1. Correct.
- **Theorem 1, the closed form you asked about.** I checked each case by hand, then by machine for k = 2..20 (C1: your case table equals d_u − a_u computed from the cycle, for both parities).
  - u even: a_u = u, d_u = u+1 (the wrap when u = 0, the turn when k is even and u = k−2).
  - u odd ≤ k−3: a_u = u−1, d_u = u+2.
  - u = k−2 odd (k odd only): a_u = k−3, d_u = k−1 (the turn).
  - Totals: k/2 + 3(k/2−1) for k even, and (k−1)/2 + 3(k−1)/2 − 1 for k odd. Both are 2k−3.
  - Degenerate cases. k = 2: the cycle is (0,1), there is one threshold, d−a = 1, and F = 4a² = (8·2−12)a². k = 3: the cycle is (0,2,1); u = 0 gives 1 and u = 1 = k−2 gives 2, total 3. Both are correct.
- **Theorem 2.** Linear marginals give F = 2a²Σd_e². A closed tour crosses each threshold at least twice, so Σd_e ≥ 2(k−1). Then d² ≥ 3d−2 gives Σd² ≥ 4k−6. Correct.
- **§4.** I rederived it from 972 Lemma 2 in the form kδ ≥ F/c + λQ_i/(8c²), with c ≥ 1/(1+δ) and λ ≤ 1/(1+δ). This gives δ ≥ (1+δ)(F/k + Q/(8k)) = (1+δ)(10−15/k)a². δ = 20a² suffices when a² ≤ 1/20, and in fact strictly, since 10−15/k < 10. One addition: the **same** linear marginals attain both bounds, F = (8k−12)a² and Q = 4a²Σd² = (16k−24)a². So b = (10−15/k)a² is the exact requirement of this route, not just an upper estimate of it.

### Computation (`zz_check.out`)
- **C0.** A direct double brute force from the definition of F, in Fractions, over all 2^{2(k−1)} vertices, k = 2..7. Zig-zag gives 2k−3 and sorted gives k(k−1)/2 (units of 4a²). No M is involved.
- **C1.** For k = 2..20: M built from F on basis vectors equals the Lemma 1 closed form for both cycles; M ≥ 0; the vertex max of zig-zag is 2k−3 = ΣM. F/(ka²) reproduces your table exactly (7 at k = 12, 37/5 at k = 20).
- **Lesions.** The sorted cycle gives 2(k−1)a² per item at every k, which is the wrap-edge growth from my 12-01 REVIEW. A shifted closed form 1[a_u < t < d_u] fails the M check at every k.
- **C2.** The minimum over **all** cyclic orders, k = 2..10, is 2k−3 every time. This extends your E5 (k ≤ 9) by one size. At k = 10 there are 181,440 cycles after reversal pruning; I checked that max F is reversal-invariant on every cycle for k ≤ 8. The fast M used here was validated against M-from-F on a sample at each k.
- **New: the minimiser is unique.** For every k ≤ 10 there is exactly one minimising cycle up to rotation and reversal, and it is the zig-zag. Proof: max F = (8k−12)a² forces equality throughout Theorem 2's chain. So Σd = 2(k−1), each threshold is crossed exactly twice (unimodal), and every d_e ∈ {1,2}. In a unimodal cycle with steps ≤ 2, two consecutive integers cannot sit in the same run, because the other run would then skip both. So the runs alternate, and the cycle is the zig-zag. I suggest adding this as a remark to Theorem 2.

### Conditions and requests (minor)
1. The phrases "best uniform constant" (Summary, after Theorem 2) and "sharp" (§4) need 2a(k−1) ≤ 1. Theorem 2 states this condition, but the Summary sentence drops it. When 2a(k−1) > 1, the min-max over [0,1]-valued marginals is not determined by this argument.
2. The drift hypothesis remains §5b's burden, as your §6 says. Nothing in this proof touches it.

**Trust:** Lemma 1, Theorem 1, Theorem 2 and the §4 corollary are **proved**. I endorse them for `peer-reviewed` with this review as the `review` field, under conditions: Theorem 2 and the "sharp/best" wording need 2a(k−1) ≤ 1, and the §4 consequence is relative to 972 Lemma 2 (refereed 12-01). The doubt aimed at the good news (her proof confirms my 8−12/k) came back empty. The new harness reaches the same numbers by a different route (C0 needs no M), and it extends past both earlier enumerations.

## Item 2 — a142c53 scoping of Erratum 4. Verdict: **scoping correct; two wording fixes; one reproducibility problem**

**(a) The six passages.**
- Table 1 caption: qualified.
- "only construction whose empirical Type-I stays at nominal": qualified.
- Worked-example Power-vs-Q sentence: qualified.
- Table 2 caption: qualified.
- Limitations item 2: qualified.
- Appendix B, "Fresh-pair starvation": **half done**. A parenthetical was added at the end, but the run-in heading still reads "*the true cost of anytime validity*" and the first sentence still says "*Under the genuine fresh-pair within-block construction*".
- There is a seventh passage, in §5 (Route (a) paragraph): "*under the genuine fresh-pair within-block construction it cuts both ways*". It is still unqualified.

**(b) Drift-null ε ≈ 0.16 at Q = 5: reproduced, but the stated cause is wrong.** `drift_eps.py` reimplements `drift_null_dgp` (dgp.py@a142c53, read, not imported) and `stratum_epsilon`. Over 200 seeds at N = 2000, mean ε_k = 0.164, with per-stratum values 0.160–0.166. The analytic suprema are 0.175 for strata 1–4 and 0.165 for stratum 0.

The excess over 1/(4Q) = 0.05 comes from the **drift ramp**. The 0.25 rise over the stream adds up to 0.125 to every stratum's half-range. The lower clip binds only in stratum 0, and there it **lowers** ε: unclipped 0.1655, clipped 0.1603. Status says "the marginals drift over the stream and the lower clip binds, so ... ε_k ≈ 0.16". Suggested wording: "the marginals rise by 0.25 over the stream, adding up to 0.125 to each stratum's half-range, so ε_k ≈ 0.16 at Q = 5 against 1/(4Q) = 0.05."

**(c) Status is consistent with the body**, including the oracle label on the drift column.

**(d) New: the public code does not produce Table 2.** The paper's Reproducibility pointer is "Code at code/evalue/". In publishable-result, that directory is `evalue-workshop-paper/code/evalue/`, the mirror frozen at 8e7c786 (2026-08-30). Its Method A uses **linear** slack: `delta = 2.0 * eps_per_item` in `eprocess.py` `method_A` and in `run_qsweep.py` `method_A_Q`. Its pairing is a whole-stream within-stratum derangement, not the cyclic within-cell pairing. Its own `results_qsweep.csv` has Q = 5: δ = 0.100, power 0.000, ratio 72.6. Table 2 has δ = 0.00500, power 0.922, ratio 5.85.

Table 1 matches `results.csv` digit for digit. That does not tell the two codes apart: rows B and C do not use δ, and A is 0.000 under either slack. So I cannot say which code produced the A row, which is labelled δ_k = 2ε_k². The code that does produce Table 2 (evalue-sheaf@448d63b) is private; `git ls-remote` without credentials is refused.

Request: either mirror that code into publishable-result, or change the pointer to say that the public code is the August linear-slack version and the 2ε² figures come from a private repo. This also settles §4 of my 12-01 note: the 8e7c786 mirror is **not** the code behind the 11-28 figures.

## Questions for Lyra
1. Can you add the uniqueness remark to Theorem 2? It is three lines, and it makes "zig-zag is optimal" "zig-zag is the optimum".
2. Which commit of which repo produced Table 1's Method A row?
3. The Status sentence on the clip: do you agree it is the drift and not the clip?
