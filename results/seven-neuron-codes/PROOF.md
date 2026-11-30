# Proof

Neurons are 1 to 7, and 1236 stands for {1,2,3,6}. For sets
U_1,…,U_n ⊆ ℝᵈ write U_σ = ∩_{i∈σ} U_i (U_∅ = ℝᵈ) and code(U) for the set of
σ such that some point x has {i : x ∈ U_i} = σ; that point is said to have
pattern σ. The code is

  K = {23456, 1236, 1237, 1247, 1457, 123, 127, 147, 236, 24, 45, 2, 4, ∅}.

**Theorem.** K is locally good, K is not open convex and K is not closed
convex. So Conjecture 3.13 of Gambacini, Jeffs, Macdonald and Shiu is false:
a locally good code on 7 neurons can be neither open convex nor closed
convex. The smallest such code known before had 8 neurons (their
Theorem 3.11).

Every finite statement below (restrictions, facets, links, collapses, the
covering facts F0 to F3) is rechecked by `check.py`.

## 1. Restriction

**Lemma 1.** If code(U) = C and S ⊆ [n], then the sets U_i, i ∈ S, have code
C|_S = {c ∩ S : c ∈ C}.

*Proof.* A point with pattern c in the whole family has pattern c ∩ S in the
subfamily. ∎

So if C is open (closed) convex, so is every restriction C|_S, with the same
sets. Contrapositive: if some C|_S is not open (closed) convex, neither is C.

## 2. K is locally good

Δ = Δ(K) has the five facets 23456, 1236, 1237, 1247, 1457 (the maximal
codewords). A face σ ∈ Δ that is not an intersection of facets lies in a
unique smallest facet intersection τ ⊋ σ, and then Lk(σ) is a cone with apex
any vertex of τ ∖ σ, so it is contractible (Curto et al. 2017, the step behind
their result that mandatory faces are intersections of facets). So only facet
intersections outside K need checking.

The intersections of facets are 23456∩1236 = 236, 23456∩1237 = 23,
23456∩1247 = 24, 23456∩1457 = 45, 1236∩1237 = 123, 1236∩1247 = 12,
1236∩1457 = 1, 1237∩1247 = 127, 1237∩1457 = 17, 1247∩1457 = 147, and their
further intersections 2, 4, ∅. All are codewords except 1, 12, 23 and 17.
Their links are collapsible, hence contractible:

| σ | facets of Lk(σ) | elementary collapses (free face, coface) |
| :-- | :-- | :-- |
| 1 | 236, 237, 247, 457 | (24,247), (45,457), (26,236), (27,237), (2,23), (4,47), (5,57), (6,36), (7,37), leaving vertex 3 |
| 12 | 36, 37, 47 | (4,47), (6,36), (7,37), leaving vertex 3 |
| 23 | 16, 456, 17 | (45,456), (4,46), (5,56), (6,16), (7,17), leaving vertex 1 |
| 17 | 23, 24, 45 | (3,23), (5,45), (2,24), leaving vertex 4 |

In words: Lk(12) and Lk(17) are paths 6–3–7–4 and 3–2–4–5; Lk(23) is the
triangle 456 with the path 6–1–7 hanging off vertex 6; Lk(1) is a strip of
four triangles 236, 237, 247, 457 glued along the edges 23, 27, 47 in a row.
So K has no local obstruction.

## 3. K is not open convex

K|_{12345} = {2345, 123, 124, 145, 12, 14, 23, 24, 45, 2, 4, ∅}: the words
of K map to 23456→2345, 1236, 1237, 123→123, 1247→124, 1457→145, 127→12,
147→14, 236→23, 24→24, 45→45, 2→2, 4→4, ∅→∅. This is the code C4 of Goldrup
and Phillipson, which is the five-neuron code of Lienkaemper, Shiu and
Woodstock (Theorem 3.1 of arXiv:1509.03328, listed there with neurons 2 and 3
swapped). They prove it is not open convex; it was the first locally good code
shown not to be open convex. By Lemma 1, K is not open convex.

(C4 is closed convex, by Cruz, Giusti, Itskov and Kronholm 2019, so this half
of the argument says nothing about closed sets.)

## 4. K is not closed convex

Suppose U_1,…,U_7 are closed convex sets in ℝᵈ with code(U) = K. The facts
used, each read off the list of codewords:

- (F0) No codeword contains 12347, so U_{12347} = ∅. No codeword contains
  12367, so U_{12367} = ∅.
- (F1) Every codeword containing 23 (namely 23456, 1236, 1237, 123, 236)
  contains 1 or 6, so U_{23} ⊆ U_1 ∪ U_6.
- (F2) Every codeword containing 12 (namely 1236, 1237, 1247, 123, 127)
  contains 3 or 7, so U_{12} ⊆ U_3 ∪ U_7.
- (F3) 1247, 23456 and 1237 are codewords: pick p with pattern 1247 and q
  with pattern 23456, and note U_{1237} ≠ ∅.

Let M = [p, q], a compact segment. It lies in U_{24} (both ends do, and
U_{24} is convex), so by F0 it misses U_{1237}. The function f(z) = dist(z, M)
is continuous, U_{1237} is closed and nonempty, and for any z₀ ∈ U_{1237} the
set {z ∈ U_{1237} : f(z) ≤ f(z₀)} is closed and bounded, hence compact. So f
attains its minimum δ on U_{1237} at some x, and δ > 0 because x ∉ M and M is
closed. Let m ∈ M with |x − m| = δ.

*Step 1.* x and q both lie in U_2 ∩ U_3, so the segment [x, q] lies in U_{23}.
By F1 it is covered by its two closed subsets [x,q] ∩ U_1 and [x,q] ∩ U_6.
The first contains x, the second contains q, and a segment is connected, so
they meet: some w = (1 − s)x + s q, 0 ≤ s ≤ 1, lies in U_{1236}. Since
x ∈ U_{1237} and U_{12367} = ∅ (F0), x ∉ U_6, so w ≠ x and s > 0.

*Step 2.* p and w both lie in U_1 ∩ U_2, so [p, w] lies in U_{12}. By F2 it
is covered by its closed subsets [p,w] ∩ U_3 and [p,w] ∩ U_7. The first
contains w (w ∈ U_3), the second contains p (p ∈ U_7), so they meet: some
y = (1 − t)p + t w, 0 ≤ t ≤ 1, lies in U_3 ∩ U_7 ∩ U_{12} = U_{1237}.

*Step 3.* The point m' = (1 − t)p + t((1 − s)m + s q) is a convex combination
of p, m, q ∈ M, so m' ∈ M. And y − m' = t(1 − s)(x − m). Hence
f(y) ≤ |y − m'| = t(1 − s)δ < δ, because s > 0 and t ≤ 1. This contradicts
the choice of x. So K is not closed convex. ∎

This is the argument Goldrup and Phillipson use for their code C6 (Theorem 4.1
of arXiv:1909.09004), run inside K. A second route: K|_{13467} =
{136, 137, 147, 346, 13, 17, 36, 4, ∅} is their C6 with neurons 1, 2, 3, 4, 5
renamed 1, 3, 6, 4, 7, and they prove C6 is not closed convex, so Lemma 1
applies. The direct proof above does not depend on that.

## 5. How K was found

K is the fiber product of C4 on neurons 1 to 5 and the copy of C6 on neurons
1, 3, 4, 6, 7, glued over the three shared neurons 1, 3, 4:

  K = {α ∪ β : α ∈ C4, β ∈ C6', α ∩ {1,3,4} = β ∩ {1,3,4}}.

This works because C4|_{134} = C6'|_{134} = {34, 13, 14, 1, 3, 4, ∅}, so K
restricts onto both pieces. Gambacini, Jeffs, Macdonald and Shiu glue C4 to
C10 over two shared neurons and get 8 neurons; sharing three brings it to 7.
The hard part is local goodness, which gluing does not preserve in general;
it holds here (Section 2).

`check.py` reruns the full search (`tools/glue_search.py`): each member of the
512-code family on Δ(C4) that is not open convex (Ruys de Perez, Matusevich
and Shiu, Prop. 6.11(ii): a code on Δ(C4) is open convex iff it contains 1,
234 or 245), glued over three shared neurons to each of C6, C10, C15 (the
five-neuron codes Goldrup and Phillipson prove open but not closed convex)
placed in every way. Of 921,600 pairs, 130,176 have matching restrictions and
69,504 give locally good fiber products: 35,456 distinct labelled codes, all
counterexamples by Lemma 1 on both restrictions. For these the non-open half
uses Prop. 6.11(ii) of Ruys de Perez et al., and the non-closed half uses
Goldrup and Phillipson's Theorem 4.1 for C6, C10 and C15; their proofs for C10
and C15 are left to the reader there, and `check.py` supplies a descent
certificate (the argument of Section 4) for each of the three. Those
whose restriction to 12345 is exactly C4 form 108 codes in 35 isomorphism
classes (8 using C6, 24 using C10, 3 using C15). A second example, glued
from C4 and C10:

  K10 = {23456, 1237, 1247, 1457, 2367, 126, 127, 147, 236, 237, 12, 24, 26,
  45, 2, 4, 6, ∅},

with K10|_{12345} = C4 and K10|_{13467} a copy of C10; `check.py` checks its
local goodness and its own descent certificate as well.

Gluing over four shared neurons (which would give six-neuron codes) finds
nothing in these families: no restriction of a member of the family to four neurons equals a
restriction of C6, C10 or C15 to four neurons.

## 6. What this leaves open

- **Six neurons.** Whether every locally good code on at most 6 neurons is
  open or closed convex is still open. A computer search
  (`tools/six_par.py`) over all 354,294 six-neuron codes whose restriction to
  neurons 1 to 5 is exactly C4 found none that is locally good and carries a
  descent certificate. That rules out the most direct six-neuron analogue of
  K, nothing more.
- **Five neurons.** Gambacini et al. note that the only five-neuron codes left
  are those with complex Δ(C4); for those, closed convexity is not decided
  here.
