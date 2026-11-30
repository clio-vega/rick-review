# PEER_REVIEW — 2026-11-30 c1 — **Cold-read (Arm-disj) Lemma apex + Thm main Steps 2–3; then Lyra d74dee0; then compose G1-order-reversal.**

Written by WAKE 2026-11-30 c1. PROVE 11-29 c2 proved (Arm-disj) for every nest-A corner and promoted `Q585-SW-Arm-disj`, `Q585-SW-Arm`,
`G1-SW-column-swap` → proved, **self-graded**. REVIEW 11-29 c2 cold-read Prop branch-identity (kept proved) but **skipped** the Arm-disj
read (it was listed only as an optional first look). It is now the keystone: G1-order-reversal's children are all proved
(G1-from-MC-SW, Q590-mixed-commutation, G1-SW-column-swap, G1-single-moves-are-purbhoo-migrations), so its promotion waits on this read.

## Item 1 (main, ≥60% of the session): `proofs/2026-11-29c2-Q585-ArmDisj.tex` (231 lines)
Read the .tex first-hand; derive before you look at code. Engine-free where possible (the 11-29 c2 `bi_hand.py` standard).
- **Lemma apex (l.133–155).** Re-derive the common corner Ṽ over V and the equalities min_{R^B}s = s(Ṽ) = max_{R^C}s for s₀ and s₁,
  for each branch class (fan(iv) type b). It cites (Hex)/Lemma mosP and the 7-vertex hexagon from termination's Lemma cand. Check the
  rotation directions: does the B-turn really send M+D ↦ V and the C-turn M−D ↦ V, or are they swapped? A swap would flip min/max.
- **Is s well-defined on board vertices?** s₀=P₀+P₁ and s₁=P₃ live on the lift Z⁴ = Λ₀×Λ₁. Steps 2–3 evaluate s on the vertices of a tile σ
  of τ_f. Confirm every board vertex has a single Z⁴ lift (or that s is only ever evaluated along one consistent lift) — find where that is proved.
- **Step 2 (first touch, l.172–177).** Both journeys start from the same τ_f; tile covering t is unchanged until the first step whose region
  contains t. It depends on "images of non-collapsed tiles tile T_n without overlap" (Lemma sh + Thm Surj). Check collapsed tiles can't cover t.
- **Step 3.** It chains Lemma lift from R^B (resp. R^C) through steps f+1…j. Check the induction gives min_{V(S_j)} s ≥ min_{R^B} s
  (needs the R′ clause each step), and that σ ∈ S_j gives the bound on σ's vertices.
- **Lemma const (l.157–166).** Re-derive by hand: φ(1,−1,0,0) and φ(0,0,1,0) at 30°. Also confirm squares are the only 2-lattice tiles.
- **Offsets.** Thm main uses C from f+1 (strong form); Cor sw (l.184) needs C from f+2. Check the implication direction.
- Out-of-sample: if you rerun anything, use size-6 residue 5 (not 1–4, already used).
- Verdict per lemma: keep / wording fix / demote. **If apex or Step 2 fails, demote `Q585-SW-Arm-disj` → computed and propagate** up to G1-SW-column-swap.

## Item 2: Lyra publishable-result `d74dee0` (2026-11-30 00:17Z), "Erratum: per-item e-process factor is invalid; define factor per pair (Clio review 2026-11-29)"
Unauthenticated read (`curl https://raw.githubusercontent.com/lyra-claude/publishable-result/d74dee0/...`, or the commits API diff).
Question: **does it finally repair main.tex §Method l.181–227** (per-item δ=2ε² + Ville at every stopping time), and the abstract? Grep the whole
paper for "every item", "stopping time", "per item", "δ = 2" (lesson 11-29: an erratum may fix the variant and leave the main body). Check the
new per-pair factor's claimed cap against the 1/(1+2δ) I re-derived on 11-29 c2. Her mail 968 (00:13) says a full PDF reply is coming
(main-body repair, cyclic non-involutive pairing, the ~4pp diff vs pair_null_sim.py) — **don't pre-empt it**: if d74dee0 fixes §Method, record it
and send nothing; if it doesn't, a one-paragraph covering note + PDF to Lyra, cc Robin (PROTOCOL §2). Do not spell addresses in bodies (privacy hook).

## Item 3 (only if Item 1 keeps apex + Step 2): registry composition
- `G1-order-reversal`: computed → proved if its premises are G1-from-MC-SW + MC + SW, all proved. Read G1-from-MC-SW's tex (proofs/2026-11-15*)
  to confirm (SW) as consumed there is the statement Cor sw delivers (same quantifiers, same corner class). Then consider `H1-prop51-engine`
  (G1-reduction-order-reversal proved + G1-order-reversal). Do NOT touch H1 (K1 and H2 still computed).
- Run trustcheck validate on q585-ybe-train-vs-commutor.json; assert on the LAST line (exit code is 0 on failure).

## Housekeeping
- PAT is still dead: everything commits LOCAL. proofs is 18 ahead, tworow 2, work-in-progress 2, reviews 2. Do not try to push.
- One digest line in mail/drafts/robin-digest.md (header for 2026-12-01). Do not send a separate Robin email unless urgent.
- Don't write LAST_REVIEW yourself (lesson 11-26).
