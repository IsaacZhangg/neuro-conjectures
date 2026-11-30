# Review

| Date | Reviewer | Person or AI agent | Scope | Outcome |
| :-- | :-- | :-- | :-- | :-- |
| 2026-11-30 | Independent Claude agent (Opus 5.5, effort high), not the author session | AI agent | PROOF.md, CLAIM.md, README.md, METHODS.md, FORMALIZATION.md, the Lean module, check.py, count_regions.c, mc_estimate.py | Mathematics sound with minor fixes; two documentation gaps. All points fixed below. |

The reviewer recomputed all 256 subtrees of the n = 5 count with
count_regions.c (identical to t5_jobs.txt, total 1,414,120,376), reproduced
T₄ = 57,574 from a split run, checked Kₙ = 1, 20, 260, 2800, 27216 for
n = 3 to 7 by brute force, ran check.py (passes), and checked Sections 1 to 3,
Lemma C and the E[Y] formula. It found no sorry, native_decide or axiom in
the Lean file; the Lean build itself is checked by CI.

Points raised and what was done:

1. The Monte Carlo runs and results table were not yet in the folder.
   Fixed: mc_data/, mc_results.json and the table in METHODS.md.
2. METHODS.md described linear-programming checks that no file ran. Fixed:
   lp_check.py with recorded output lp-check-output.json.
3. Corollary B needed the symmetry argument. Fixed: sign flips are matroid
   automorphisms acting transitively, which gives both bounds, and the
   closing inequality 1 − qₙ ≤ (1 + (N − m)/8)p is stated.
4. The bounds in Section 4 apply only when X(S) is nonempty, and the NBC
   criterion is the external-activity description. Fixed, with a citation.
5. METHODS.md misdescribed the check.py tolerance, and the docstring gave the
   wrong run time. Fixed.
6. The equivalence after Theorem A needed "for an order whose minimum is
   that point". Fixed.
7. Theorem A holds for every n; the lower bound is trivial when ρₙ ≥ 1.
   Fixed in PROOF.md and CLAIM.md.
8. The data should be compared with the exact E[Y]/8, not with
   n¹⁴/(6144 · 16ⁿ), and P(Y ≥ 1) ∼ E[Y] would need a second moment. Fixed
   in CLAIM.md and PROOF.md, Section 6.
9. The Lean scope was overstated in README.md and PROOF.md (Lean proves the
   support bound and that +x₁x₂x₃ is not quadratic, not the 3-cube circuit
   or T₃). Fixed.
10. Sections 1 and 2 are standard (reduced broken circuit complex, Brylawski,
    Björner, Orlik and Terao) and Section 4 is the degree-two analogue of
    Odlyzko's route for d = 1. Fixed: credited in PROOF.md, SOURCES.md and
    the catalogue; Theorem A is presented as a short observation.
11. An uncited remark about F₂ in Section 5. Removed.

No person has reviewed this result.
