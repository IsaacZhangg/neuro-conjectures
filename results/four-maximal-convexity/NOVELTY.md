# Novelty check

Checked 2026-11-29. Exa was unreachable from this session (proxy error), so
searches used Firecrawl web search, the Firecrawl research paper index (topic
search from 2025-09-01, and citing papers of arXiv:2510.20323, which returned
none), and the Emergent Mind open-problem page for this conjecture.

## Target

docs/candidates.md target 14: Jeffs' conjecture, stated as Conjecture 1.1 of
Ahmed, Crepeau, Flores, Isekenegbe, Perez and Shiu (arXiv:2510.20323, Oct
2025): a code with at most four maximal codewords is convex if and only if it
has no local obstructions and no wheels.

## What is known

- Ahmed et al. 2025 (arXiv:2510.20323): sort four-maximal codes by the nerve
  of their maximal codewords (L9 to L28). Convex iff no local obstruction for
  L9 to L23. For minimal L24 codes, convex iff no local obstruction and no
  wheel (Theorem 3.19, the "path of facets" codes have a sprocket). Open:
  non-minimal L24 and all of L25 to L28. Their Example 3.22 asks which
  supersets of the minimal code C24 are convex.
- Prabhakar, "Counterexamples to Jeffs' Conjecture on Convex Neural Codes",
  S.-T. Yau High School Science Award report, 15 Sept 2026 (instructor Saber
  Ahmed, a coauthor of the 2025 paper). Not refereed; its Section 11 says no
  professional mathematician has read its main front-obstruction proof in
  full. It claims:
  - minimal L25 and L26 codes are non-convex iff exactly one pairwise facet
    intersection lies in a third facet (k(C) = 1), and then have a sprocket;
    L27 codes (minimal or not) are convex iff no local obstruction. It says
    Ahmed's group settled minimal L25 to L27 independently and does not claim
    these as new (Section 9).
  - minimal L28 codes: 58 codes (up to renaming and duplicating neurons) are
    non-convex, have no local obstruction, and have a realization with no
    wheel. So the conjecture is false as stated (Theorem 1.1, Theorem 6.1).
  - the Example 3.22 family: of the 262,144 codes D with C24 ⊆ D ⊆ Δ(C24),
    exactly those containing one of {1}, {36}, {56}, {124} are convex
    (Theorem 7.4, split-cover pinch). The maximal non-convex member D_max has
    no partial wheel.
- Cruz, Giusti, Itskov and Kronholm (arXiv:1609.03502), Theorem 1.3: adding
  non-maximal codewords to an open convex code keeps it convex. So for any
  nerve class, a code with no local obstruction is convex whenever its
  minimal code is convex. Only supersets of non-convex minimal codes are in
  question.

## What is still open

- Non-minimal L25 and L26 codes whose minimal code is non-convex (k(C) = 1).
  Nobody has classified any superset family, and nobody has asked whether
  the conjecture holds there. Section 9 of the report covers minimal codes
  only.
- Non-minimal L24 codes beyond the single Example 3.22 family.
- Non-minimal L28 codes.
- The corrected question: which combinatorial test decides convexity for
  four-maximal codes, now that local obstructions plus wheels is not enough.

## What we could not rule out

Unpublished work by Ahmed's group (the report says they settled minimal L25
to L27, and may have gone further). A preprint after mid-November 2026 that
the indexes have not picked up.

## Verdict

The conjecture as stated is claimed disproved (Prabhakar 2026, not refereed),
so a proof of it is off the table and re-checking the counterexamples would be
verification. New and open: the convexity classification of non-minimal L25
and L26 codes (and further non-minimal L24 families), including whether the
conjecture's equivalence holds there. This result works on that.

## After the work (2026-11-30)

- New: the convexity classification of the L25 superset family (Theorem B),
  the cut wheel (ae, ac, f, b) of its non-convex codes without aef, the L25
  codes with aef whose status depends on how "no wheels" is read, the exact
  dimension 3 of C₂₅ ∪ {abd}, and the planar obstruction for every code of the
  family avoiding ace, acf and aef. We found none of these in the papers read.
- Not new, found by the independent review: the L26 family is the code C⋆ of
  Lienkaemper, Shiu and Woodstock (2017) after renaming neurons, and its
  convexity classification is Ruys de Perez, Matusevich and Shiu,
  Proposition 6.11(ii); Proposition 4.16 there gives every non-convex member
  a wheel frame, and Theorem 3.8 settles all codes on 5 neurons. Theorem A is
  kept as a re-derivation and credited. Its only additions are the cut-wheel
  certificate and the count of 384 non-convex codes with no sprocket and no
  wire wheel; those codes have the wheel frame, so they are not a new kind of
  wheel.
- Not new: the segment argument behind Lemma 2 is order-forcing (Jeffs,
  Lienkaemper and Youngs 2020). Lemma 4 is a variant of Prabhakar's Lemma 8.1.
  A four-maximal code of embedding dimension 3 was already known (Prabhakar's
  B0 code in L28).
- Verdict: new result on an open part of the problem (non-minimal L25). It
  does not settle the conjecture, which is already claimed false in L28.
