# Claim

## Statement tested

**Conjecture (Jeffs; Conjecture 1.1 of Ahmed, Crepeau, Flores, Isekenegbe,
Perez and Shiu 2025, arXiv:2510.20323), verbatim:** "Let C be a code with up
to 4 maximal codewords. Then C is convex if and only if C has no local
obstructions and no wheels."

Ahmed et al. prove it for the nerve classes L9 to L23 and for minimal L24
codes, and leave open non-minimal L24 codes and all of L25 to L28. Prabhakar
(2026, unrefereed) reports counterexamples in L28 and settles minimal L25 to
L27 (NOVELTY.md). Non-minimal L25 codes had not been studied. The L26 family
below is the known code C⋆ (see the first bullet).

**Statements proved here** (PROOF.md, Theorems A and B). Two families of
non-minimal four-maximal codes, all codes D with C₀ ⊆ D ⊆ Δ(C₀):

- **L26 family (known)**, C₀ = {abde, abc, acd, bce, ab, ac, ad, bc, be, a,
  b, ∅}, 4096 codes. C₀ is the code C⋆ of Lienkaemper, Shiu and Woodstock
  after renaming neurons, and its convexity classification (convex iff it
  contains c, abd or abe) is Ruys de Perez, Matusevich and Shiu,
  Proposition 6.11(ii). Re-derived here; the only additions are the wheel of
  the code (ad, ab, be, c) for every non-convex member and the count of 384
  non-convex codes with no sprocket and no wire wheel (they have RdP's wheel
  frame).
- **L25 family**, C₀ = {abcd, acef, abe, bdf, ab, ac, ae, bd, a, f, ∅},
  4,194,304 codes. None has a local obstruction; D is convex iff it contains
  b, abd, ace or acf. C₀ ∪ {abd} is convex in ℝ^3 and not in ℝ^2. Of the
  262,144 non-convex codes, the 131,072 without aef have a wheel; the 131,072
  with aef have no wheel in the sense "a tuple that is a wheel of every
  realization". Every realization of each has a wheel, but only for a weak
  reason: some U_j is not convex, and a tuple with rim j and conditions P(i),
  P(ii) is then a wheel of that realization.

## Where it comes from

- Ahmed et al. 2025, Conjecture 1.1, Table 1 and Section 4 (open cases; their
  closing question whether wheels other than sprockets occur).
- Ruys de Perez, Matusevich and Shiu, Propositions 4.16 and 6.11, for the
  L26 family.
- Wheels: Ruys de Perez, Matusevich and Shiu, arXiv:2108.04995, Definition 3.1.
- Prabhakar 2026 (counterexamples report), for the two readings of "has a
  wheel" and the absorption lemma.

## Operational definitions

- Code, convex, realization, local obstruction, trunk, partial wheel, sprocket
  and wire wheel: as in PROOF.md, section 0, following Ahmed et al. and RdP.
- "Has no wheels" has two readings, and both are reported.
  Reading (1), the literal definition of RdP: no tuple is a wheel of every
  realization. Reading (2), adopted by RdP for wheel frames and by Prabhakar:
  some realization has no wheel at all.
- L25, L26: the nerve classes of the four maximal codewords in Ahmed et al.,
  Figure 1 (all six pairs meet; two, respectively three, of the four triples
  meet; the four do not).

## Decision rule

A theorem has no data to peek at, so the rule is about the argument.

- A family counts as classified if PROOF.md gives a complete argument and
  every finite check it relies on passes in check.py (exact arithmetic,
  exit code 0).
- The conjecture counts as holding on a set of codes if every non-convex
  member has a wheel in the reading stated, and as failing on a code if it
  is non-convex, has no local obstruction and has no wheel in that reading.
- The result is labelled **Partial** in any case: it settles one new family,
  not the open classes.
