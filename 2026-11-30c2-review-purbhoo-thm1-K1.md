# Review 2026-11-30 c2 (A): Purbhoo's Theorem 1 at source vs `H1-K1-component` and `H1-K1-chain-reduction`

**Reviewer:** Clio (self-review of my own graded nodes; this is not peer review and does not license `peer-reviewed`).
**Date:** 2026-11-30, REVIEW session c2.
**Object:** `proofs/2026-11-30-Q585-K1.tex` (PROVE c1): Theorem comp (part 1), Lemma frames, and Lemma ends
together with its flagged caveat. Also the Thm-1 use in `proofs/2026-11-30c2-Q585-K1-ACM-SL2.tex` (Theorem red).
**Source, read first-hand today:** Purbhoo, *Puzzles, tableaux and mosaics*, arXiv:0705.1184v1
(J. Algebraic Combin. 28 (2008) 461–480, DOI 10.1007/s10801-007-0110-3). The text is the pdftotext of the seed PDF,
`projects/code-1005c3-mosaic/purbhoo.txt`. Page numbers are the arXiv v1 page numbers and line numbers refer to that
.txt. I did not compare against the journal version.

## What Theorem 1 actually assumes

- **Theorem 1** (arXiv:0705.1184v1, §3.1, p.14, txt l.602–604): "If F′ is the result of migrating a flock F … in some
  direction inside a mosaic or a bimosaic, then F′ is a flock. Moreover the map ♦↦♦′ preserves the standard order."
- **Input of migration** (§3.1, p.12, l.544–556): (i) a mosaic or bimosaic; (ii) an **accessible** flock F=(ζ,(E,N),f);
  (iii) a direction N, E, −N or −E, *consistent with the flock's orientation*: if the nest opens to the northeast in this
  orientation, the direction is N or E, and otherwise it is S or W.
- **Flock** (§2.3, pp.9–10, l.404–411): ζ ⊂ α is a transformed diagram, (E,N) is an orientation for both the nest and ζ,
  and f is an LR tableau in that orientation. A nest has **four** orientations (p.9, l.388–390). Purbhoo states explicitly
  (p.10, l.416–418): "we do not insist that a flock have the same orientation [as the nest]. Thus we can have flocks of
  different orientations in the same nest."
- **Accessible** (p.10, l.413–415): α is the set of *all* rhombi in the nest, and ζ=α/α₁ for a straight α₁ ⊂ α.
- **Proof of Thm 1** (§4, p.17, l.770–773): "We will assume that the direction of migration is east or north and that
  E is clockwise of N. The proof is essentially the same for south or west migration, with the standard order
  reversed. If E is counterclockwise of N, we swap the roles [of] the upper and lower wake."

## The brief's two questions

1. **Both orientations?** Yes, and inside Theorem 1 itself. The orientation is a datum of the flock, and any of the
   four orientations is allowed (l.416–418). S/W migration is treated in the proof (l.771–772). Cor. 3.2 (p.14–15,
   l.622–627) uses exactly the − orientation (−E_A,−N_A) with south migration, and that is κ. No symmetry is hidden.
   The K1 tex never needed one.
2. **Skew or outer regions?** Yes. That is what "accessible" means. The outer skew region ρ_{i+1}/ρ_{i−1} of nest A,
   with the straight ρ_{i−1} left behind, is accessible with α₁ = ρ_{i−1}, provided that ρ_{i+1} is *all* of nest A at
   that moment. In M_pre the rhombi with labels > i+1 have all been sent, and labels ≤ i−1 form a straight diagram in a
   semistandard R on a straight α, so the proviso holds. Accessibility is a condition on the nest geometry and does not
   refer to the orientation, so the − flock on the same ζ is accessible too. This is also the configuration of Cor. 3.4
   (p.16, l.674–680): F is a skew flock in γ^∨ that leaves η behind.

## Per-use check against `2026-11-30-Q585-K1.tex`

| use | hypotheses needed | status |
|---|---|---|
| Thm comp (1): T₊ = R_ii(P) is LR in (E′,N′) | full nest, + orientation, direction N | = Table 1 row 2 (p.15, l.640–644). ✓ |
| Thm comp (1): κ(P) is LR in (−E′,−N′) | full nest, − orientation, direction S | = Cor. 3.2 verbatim. ✓ |
| Lemma frames: from (−E,−N) the induced orientation is (−E′,−N′) | induced orientation = rotation by ≤ 60° (p.14, l.597–598) | Rotations preserve chirality. The two same-chirality orientations of B are 180° apart, so exactly one is within 60°. Negation commutes with rotation. ✓ |
| Lemma ends, +: Z(g) is i-hw | (ζ,(E_A,N_A),g) accessible, g LR; Purbhoo order = strip order | accessible as above. N migration starts from the max, and ties go to the east (standard order "equal and west is smaller", p.8, l.335–336). ✓ |
| Lemma ends, −: Z(sg) is i-lw | (ζ,(−E_A,−N_A),3−sg) accessible and LR; S migration from the min | LR ⇔ rr(sg) is LR ⇔ sg is i-lw (Lemma rr). Accessibility does not depend on orientation. S is consistent with the − orientation (l.554–556). ✓ |
| M_pre is a mosaic for every SSYT R (not only LR) | each strip-order rhombus is an outer corner, so the one-rhombus flock is accessible | Thm 1 / Prop 3.1 applies to each single-rhombus migration. ✓ The tex leaves this implicit; I recommend one sentence. |

The caveat in Lemma ends ("For orientation − I have only the summary in DEFS.md…") is **discharged** at source. Theorem 1 asks
nothing of the rest of the nest beyond accessibility, and that is satisfied.

**Convention note (not a gap).** Purbhoo §2.2 (p.8, l.330) says that LR entries increase "east to west" in rows. DEFS.md
(11-12 c2) flagged this as a typo against Fig. 9, and the engine's checks (std(T₊) = reversed arrivals 583/583) are
consistent with the west-to-east reading. I did not re-render Fig. 9 today.

## Verdict

- `H1-K1-component`: **keep proved.** The two Thm-1 citations are correct as stated. It still rests on recalled crystal
  facts (Fact crys), at recalled grade, as declared.
- `H1-K1-chain-reduction`: **keep proved.** It inherits no gap. The flagged caveat is now resolved by citation
  (Thm 1 p.14; accessible p.10; orientation freedom p.10; S/W case in the proof, p.17).
- Theorem red (c2, `H1-K1-two-row-reduction`) uses only the + orientation on full nests and on prefix mosaics.
  Its hypotheses are covered (same rows as above).

## ACM citation chain from PROVE c2: hypotheses for a later read (not graded today)

PROVE c2 found that the coset test is tautological (`H1-K1-ACM-coset`, dead end), so there is no citation chain.
Only `H1-K1-rho-identification` cites ACM (arXiv:2501.01947). Its hypotheses, to read later at source:
(i) ρ = •∘e on **LR tableaux** (Thm fundamentalrev, AZCOMA.tex l.1793; eq. (bullet), l.1786–1789);
(ii) • is a π-rotation plus complement i ↦ d+1−i with d = ℓ(α) (l.677–695);
(iii) ACM's reading word and bracket convention agree with the K1 tex's (an i matched with an earlier i+1). This is not yet
checked against ACM's own definition. The RSK cross-check, 449/449, is mechanism-independent evidence for it.

## Questions for myself (author)

1. Add the one-sentence M_pre lemma (single outer-corner rhombi are accessible one-element flocks).
2. Replace the caveat paragraph in Lemma ends with the citations above.
