# Review notes: seven-neuron code K (target 102)

Reviewer: independent AI agent (not the author). Date: 2026-11-30.
Scope: README.md, CLAIM.md, PROOF.md, METHODS.md, SOURCES.md, NOVELTY.md,
codes.py, check.py, tools/glue_search.py, tools/six_par.py.

## Verdict

**Correct.** I found no mathematical error. K is locally good, not open convex
and not closed convex, so Conjecture 3.13 of Gambacini–Jeffs–Macdonald–Shiu
is false as stated. The issues below are about wording, scope and
bookkeeping, not about the proof.

## What I checked and how

### 1. Local goodness: checked independently, all faces

`review/review_check.py` is new code (standard library only, does not import
codes.py). It runs in under a second and ends with "ALL OK".

- Δ(K) has 60 faces including ∅. Its facets are 23456, 1236, 1237, 1247, 1457.
- There are 46 nonempty faces of Δ ∖ K. For **every** one of them the script
  computes the link and checks it three ways:
  (a) an exhaustive, memoised search for elementary collapses down to one
  vertex, with the collapse sequence replayed by a separate checker;
  (b) reduced homology over Q, GF(2) and GF(3), plus integer torsion from a
  Smith normal form (tested on a circle, two points and the 6-vertex RP², where
  it gives H₁ = Z/2);
  (c) whether the link is a cone.
  All 46 links are collapsible and acyclic over Z.
- The non-codeword faces that are intersections of facets are exactly 1, 12,
  17 and 23. Their link facets match PROOF.md §2: {236, 237, 247, 457},
  {36, 37, 47}, {16, 456, 17} and {23, 24, 45}. All four collapse sequences
  printed in the table replay correctly. The descriptions in words (paths
  6–3–7–4 and 3–2–4–5, the triangle 456 with a path through 1 hanging from 6,
  and the strip of four triangles) are right.
- The other 42 non-codeword faces all have cone links, as the cone argument
  in §2 says. The argument is valid: take τ to be the intersection of all facets
  containing σ, so τ ⊋ σ. Then every face of the link lies in a facet
  containing τ, so any v ∈ τ ∖ σ is an apex.
- The definitions match the source. GJMS Definitions 2.14 and 2.15 define a
  mandatory face as a nonempty face with a non-contractible link, and call a
  code locally good when it contains every mandatory face. That is the
  definition in CLAIM.md.

### 2. Restrictions and the sources

I fetched and read the PDFs of arXiv:1912.00963 (v3), arXiv:1509.03328 and
arXiv:1909.09004.

- **Lienkaemper–Shiu–Woodstock, Theorem 3.1** prints
  C = {2345, 123, 134, 145, 13, 14, 23, 34, 45, 3, 4, ∅} and states that it is
  "a non-convex, good-cover code". Here "convex" means realizable by open
  convex sets in ℝᵈ, and the paper assumes ∅ ∈ C. Swapping neurons 2 and 3
  gives Goldrup–Phillipson's C4 = {2345, 123, 124, 145, 12, 14, 23, 24, 45, 2,
  4, ∅}, which is also printed in GJMS Theorem 3.11 and in Goldrup–Phillipson
  Table 1. K|₁₂₃₄₅ = C4 (checked by my script).
- **Goldrup–Phillipson, Theorem 4.1** prints C6 = {125, 234, 145, 123, 4, 23, 15,
  12, ∅} and C10 and C15 as transcribed in check.py, and says they are
  "open convex but not closed convex". K|₁₃₄₆₇ is C6 with 1, 2, 3, 4, 5 renamed
  1, 3, 6, 4, 7 (checked). K is the fiber product of C4 and this copy of C6
  over {1, 3, 4} (checked).
- **Conjecture 3.13** reads, word for word, "Every locally good code on at most
  7 neurons is open convex or closed convex." GJMS say the smallest known
  example is the 8-neuron code of Theorem 3.11 (and C ∪ {278} in Remark 3.12).
  This matches CLAIM.md and README.md.
- **Literature.** Searches found no counterexample on at most 7 neurons. This
  includes Chan, Johnston, Lent, Ruys de Perez and Shiu, "Nondegenerate neural
  codes and obstructions to closed-convexity", SIAM J. Discrete Math. 37 (2023),
  which NOVELTY.md does not list. Its only codes that are neither open nor
  closed convex are on 8 neurons (its Example 2.8 and GJMS Theorem 3.11). The
  search was not exhaustive.

### 3. The closed-convexity argument (PROOF.md §4), line by line

- F0: no codeword contains 12347 or 12367. F1: the codewords containing 23 are
  23456, 1236, 1237, 123 and 236, and each contains 1 or 6. F2: the codewords
  containing 12 are 1236, 1237, 1247, 123 and 127, and each contains 3 or 7.
  F3: 1247, 23456 and 1237 are codewords. All checked by machine and by hand.
- Turning facts into sets is valid. "Every codeword containing σ contains i or
  j" gives U_σ ⊆ U_i ∪ U_j. A point of U_σ outside U_i ∪ U_j would have a
  pattern ⊇ σ that misses both, and that pattern is a codeword.
- M = [p, q] ⊆ U₂₄. U₁₂₃₇ ∩ U₂₄ = U₁₂₃₄₇ = ∅, so M misses U₁₂₃₇.
- **The minimizer exists.** f = dist(·, M) is continuous. Its sublevel set
  within U₁₂₃₇ is closed, and it is bounded because M is compact. U₁₂₃₇ ≠ ∅. So
  f attains its minimum. Nothing assumes the U_i are bounded, and unbounded
  closed sets are handled correctly. δ > 0 because x ∉ M and M is closed.
- **Step 1.** x, q ∈ U₂₃, and the segment [x, q] is covered by two closed sets.
  One contains x and the other contains q, so they meet by connectedness. This
  also works when x = q would make the segment a point, but that cannot happen
  because the patterns differ. s > 0 because x ∉ U₆: x ∈ U₁₂₃₇ and U₁₂₃₆₇ = ∅.
  The case s = 1 (w = q) is impossible, since q ∉ U₁, but it does no harm either.
- **Step 2.** p, w ∈ U₁₂, and w ∈ U₃, p ∈ U₇, so y ∈ U₁₂₃₇ on [p, w]. The case
  t = 0 (y = p) is impossible because p ∉ U₃. In any case it would give
  f(y) = 0 < δ, which is still a contradiction.
- **Step 3.** I checked the identity y − m′ = t(1−s)(x − m) symbolically, and
  numerically on 1000 random rational instances. m′ = (1−μ)p + μq with
  μ = t((1−s)λ + s) ∈ [0, 1], where m = (1−λ)p + λq, so m′ ∈ M. Since s > 0 and
  t ≤ 1, t(1−s) < 1, so f(y) < δ. The argument is correct and is more careful
  than the "interior of the triangle" step in Goldrup–Phillipson's own proof.
- **Edge cases.** d = 0 cannot realize a code with two distinct nonempty
  patterns. For d = 1 the argument holds verbatim. All sets used are nonempty
  by F3.
- **Stimulus-space convention.** GJMS Definition 2.4 allows any stimulus space
  X ⊆ ℝᵈ, with code(U, X), U_∅ := X, and each U_i ⊆ X. Remark 2.5 then takes
  X = ℝᵈ throughout. The proof covers the general definition too. For
  nonempty σ, the region of σ does not depend on X. And ∅ ∈ code(U, X) implies
  ∅ ∈ code(U, ℝᵈ). So code(U, X) = K forces code(U, ℝᵈ) = K, and both Lemma 1
  and §4 apply. LSW's definition likewise allows X ⊋ ∪U_i. (This assumes
  "closed" means closed in ℝᵈ, the standard reading.)
- The general `descent_certificates` routine in codes.py, which K10 relies on,
  is sound. I traced conditions (0) to (3): each step is the argument above
  with τ, α, β, i, j, k, l in place of the fixed labels. An empty s1 or s2
  automatically fails the covering test, since ∅ ∈ C.

### 4. Restriction lemma (§1)

The lemma is correct. Every point has a pattern c ∈ C, and its pattern in the
subfamily is c ∩ S, so the subfamily's code is exactly C|_S. The same sets are
used, so openness and closedness carry over. The lemma is applied correctly to
C4 (open sets) and, as a second route, to C6 (closed sets). GJMS state the same
fact after their Definition 2.9.

### 5. Section 5 counts

I reran `python3 check.py` in full mode (64 s, PASS) and got: 921,600 pairs,
130,176 matching, 69,504 locally good fiber products, 35,456 distinct codes,
108 restricting exactly to C4, and 35 isomorphism classes (C6: 8, C10: 24,
C15: 3). Overlap 4 gives 921,600 pairs with 0 matching restrictions. All
match the files. I restored the committed check-output.json afterwards.
K10 also checks out in my script: it is locally good, K10|₁₂₃₄₅ = C4, and
K10|₁₃₄₆₇ is C10 under 1, 2, 3, 4, 5 → 1, 6, 7, 3, 4.

## Issues found (none affects the theorem)

1. **README overclaims on overlap 4.** The README's "How" bullet says "gluing
   over four shared neurons is impossible". The check shows only that no member
   of the 512-code family on Δ(C4) and no placement of C6, C10 or C15 agree on
   four neurons. PROOF.md §5 states this narrower fact correctly. The README
   should say "impossible for these pieces" or similar.
2. **The 35,456 count rests on more citations than K does.** PROOF.md §5 says
   they are "all counterexamples by the argument above (Lemma 1 on both
   restrictions)". For codes other than K, non-open convexity rests on Ruys de
   Perez–Matusevich–Shiu Prop. 6.11(ii) (cited, not checked here). Non-closed
   convexity of C10 and C15 rests on Goldrup–Phillipson Theorem 4.1, whose proof
   for C10 and C15 is "left to the reader", backed here by the descent
   certificates in check.py. The wording should say that these codes are
   counterexamples given those cited results. K itself depends only on LSW
   Theorem 3.1.
3. **Dangling reference.** PROOF.md §6 says "See README.md for the computer
   search over six-neuron codes whose restriction to five neurons is C4", but
   README.md has no such content. METHODS.md item 4 describes
   tools/six_par.py, but no result of that search is reported anywhere.
   tools/six_par.py also imports six_search without using it.
4. **NOVELTY.md and SOURCES.md omit Chan, Johnston, Lent, Ruys de Perez and
   Shiu, SIAM J. Discrete Math. 37 (2023).** This paper gives general criteria
   against closed convexity (rigid structures) that cover arguments like the
   one in §4. It has no example on at most 7 neurons, so novelty stands, but
   it should be cited.
5. **CLAIM.md could state the stimulus-space point.** CLAIM.md defines
   realizations in ℝᵈ, which matches GJMS Remark 2.5. One sentence noting that
   for a code containing ∅ the general stimulus-space definition (GJMS
   Def. 2.4) gives the same answer would close off that objection.
6. **Minor wording in §2.** "Their links are collapsible" is accurate. The phrase
   "Curto et al. 2017, the step behind their result" is vague, but the cone
   argument given right there is complete, so nothing depends on the citation.
7. **docs/candidates.md** (outside this folder) still lists target 102 as
   open. That is bookkeeping for the author; I did not edit it.
