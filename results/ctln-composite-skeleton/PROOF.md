# Proof

## Setting

A CTLN on a finite loopless digraph G with vertex set [n] has weights
W_ii = 0, W_ij = -1 + ε if j → i, and W_ij = -1 - δ if j ↛ i (i ≠ j), with
legal parameters θ > 0, δ > 0 and 0 < ε < δ/(δ + 1). The fixed point equation
is x = [Wx + θ1]₊. G is a **permitted motif** if [n] ∈ FP(G), that is, there is
a fixed point with every coordinate positive. Such an x solves the linear system
(I - W)x = θ1, and conversely any positive solution of that system is a fixed
point (full support leaves no off-support condition). When I - W is invertible
(part of the source's nondegeneracy condition), G is permitted if and only if
the unique solution of (I - W)x = θ1 is positive.

A **composite graph** (Curto, Geneson & Morrison 2019, Definition 5.1) with
skeleton Ĥ on [N] and nonempty components G_1, …, G_N on disjoint vertex sets
τ_1, …, τ_N keeps the edges inside each G_i, and for u ∈ τ_i, v ∈ τ_j with i ≠ j
has u → v if and only if i → j in Ĥ. Write Ŵ for the CTLN matrix of Ĥ and W_i
for that of G_i. For k ∈ τ_i and l ∈ τ_j with j ≠ i, the composite matrix has
W_kl = Ŵ_ij: it depends only on the two blocks. The principal submatrix of W on
τ_i is W_i.

Conjecture 5.8 of the source: if Ĥ is permitted, G is permitted if and only if
every G_i is permitted. The forward direction is Theorem 5.2 of the source. We
show the backward direction is false (Theorem 3), true for skeletons with at
most three vertices (Theorem 5), and reduce it in general to an N × N system
(Lemma 1).

## Lemma 0 (total activity of a permitted component)

If x > 0 solves x = Wx + θ1 for a CTLN on m ≥ 1 vertices, then
θ/(1 + δ) < Σ_k x_k < θ/(1 - ε).

*Proof.* (This is CGM Lemma 3.1; we include the short argument.) For m = 1,
Σx = θ, which lies strictly between the bounds. For m ≥ 2, let X = Σ x and fix
a vertex k. Row k reads x_k = θ - Σ_{l≠k} x_l + ε A - δ B, where A is the
total activity of the in-neighbours of k and B that of the other vertices
l ≠ k, so A + B = X - x_k. Hence X = θ + εA - δB. Since A, B ≥ 0 and
A + B = X - x_k < X, we get X ≤ θ + εA < θ + εX, so X < θ/(1 - ε) (ε < 1),
and X ≥ θ - δB > θ - δX, so X > θ/(1 + δ). ∎

So the normalized mass s = Σx/θ of a permitted motif satisfies
1/(1 + δ) < s < 1/(1 - ε), and d = 1/s lies in the open interval
(1 - ε, 1 + δ).

## Lemma 1 (reduction to the skeleton)

Let G be a composite graph with skeleton Ĥ and components G_1, …, G_N, each
permitted, with I - W_i invertible. Let y⁽ⁱ⁾ = (I - W_i)⁻¹θ1 > 0, let
s_i = Σ_k y⁽ⁱ⁾_k / θ and D = diag(1/s_1, …, 1/s_N). Then G is permitted if and
only if the N × N system

  (D - Ŵ) X = θ1                                          (★)

has a solution with X > 0. The map x ↦ (Σ_{k∈τ_i} x_k)_i is a bijection from
solutions of (I - W)x = θ1 to solutions of (★); in particular I - W is
invertible if and only if D - Ŵ is (a square system has exactly one solution
exactly when its matrix is invertible, and the bijection preserves the number
of solutions).

*Proof.* Let x solve (I - W)x = θ1 and put X_i = Σ_{k∈τ_i} x_k. For k ∈ τ_i,

  x_k = Σ_{l∈τ_i} (W_i)_{kl} x_l + t_i,  t_i := θ + Σ_{j≠i} Ŵ_ij X_j,

because every vertex of τ_j (j ≠ i) enters row k with the same weight Ŵ_ij. So
(I - W_i) x_{τ_i} = t_i 1 and, since I - W_i is invertible,
x_{τ_i} = (t_i/θ) y⁽ⁱ⁾. Summing over τ_i gives X_i = t_i s_i, that is
X_i / s_i = θ + Σ_j Ŵ_ij X_j (Ŵ_ii = 0): X solves (★).

Conversely, let X solve (★) and put t_i = X_i / s_i = θ + Σ_{j≠i} Ŵ_ij X_j and
x_{τ_i} = (t_i/θ) y⁽ⁱ⁾. Then Σ_{τ_i} x = t_i s_i = X_i, and for k ∈ τ_i,
(Wx)_k + θ = (t_i/θ)(W_i y⁽ⁱ⁾)_k + t_i = (t_i/θ)(y⁽ⁱ⁾_k - θ) + t_i = x_k. So x
solves (I - W)x = θ1. The two maps are inverse to each other (x is determined
by X through t), which gives the bijection. Since y⁽ⁱ⁾ > 0 and s_i > 0, x > 0
if and only if every t_i > 0, if and only if X > 0. ∎

With every component a single vertex (s_i = 1, D = I), (★) is the skeleton's
own system. By Lemma 0, each diagonal entry d_i = 1/s_i lies in
(1 - ε, 1 + δ). So the conjecture holds for a skeleton Ĥ whenever (★) has a
positive solution for every D in that open box, and it fails for Ĥ as soon as
some realizable D (one coming from actual permitted components) gives no
positive solution.

## Theorem 3 (counterexample)

Let H be the skeleton on {0, 1, 2, 3} with edges 0 → 1, 0 → 2, 1 → 3, 2 → 0.
Replace vertex 1 by I₂, two vertices with no edge between them, and keep the
other three vertices as single-vertex components. The composite graph G has 5
vertices, 0, 1a, 1b, 2, 3, and edges

  0 → 1a, 0 → 1b, 0 → 2, 1a → 3, 1b → 3, 2 → 0.

For every legal choice of θ, δ, ε:

1. H is permitted: every vertex of H has in-degree 1, so each row of Ŵ sums to
   -3 + ε - 2δ, and x = θ/(4 + 2δ - ε) · 1 > 0 solves x = Ŵx + θ1.
2. I₂ is permitted: x = θ/(2 + δ) · (1, 1). Single vertices are permitted
   (x = θ).
3. G is not permitted. Its system (I - W)x = θ1 has the unique solution

   x_0 = x_1a = x_1b = x_2 = θδ/q,   x_3 = -θε/q,
   q = 2δ² - 2δε + 4δ - ε > 0,

   and det(I - W) = -δ²ε q ≠ 0.

`q > 0` because ε(δ + 1) < δ gives ε(2δ + 1) < 2ε(δ + 1) < 2δ ≤ 2δ² + 4δ.

*Proof of 3.* A direct check of the five equations (or Cramer's rule; the
cofactor computation is in check.py, step 1b, and in the Lean module). It also
follows from Corollary 4 below with p = δ/2, which explains it. ∎

So the premises of the conjecture hold and its conclusion fails, for all legal
parameters, not only for some. The source's standing nondegeneracy condition
(every principal submatrix of I - W and every Cramer matrix nonsingular) holds
for H, I₂ and G at ε = 1/4, δ = 1/2 and at 60 random rational legal parameter
points, checked in exact rational arithmetic (check.py, step 2); each of these
determinants is a polynomial in (ε, δ) that is not identically zero, so the
condition holds for all legal parameters outside a finite union of algebraic
curves.

## Corollary 4 (exact threshold at vertex 1)

Keep H and single vertices at 0, 2 and 3, and put an arbitrary permitted
component C at vertex 1, with s = s(C) and p = 1/s - 1 ∈ (-ε, δ) (Lemma 0).
Then the composite graph is permitted if and only if

  p < δ² / (2δ + ε).

In particular every independent set I_m (m ≥ 2) at vertex 1 gives a
counterexample, for every legal parameter choice: I_m has s = m/(m + δ(m - 1)),
so p = δ(m - 1)/m ≥ δ/2 > δ²/(2δ + ε).

*Proof.* By Lemma 1 it suffices to study (★) with D = diag(1, 1 + p, 1, 1).
Writing S = X_0 + X_1 + X_2 + X_3 and π(i) for the in-neighbour of i in H
(π(0) = 2, π(1) = π(2) = 0, π(3) = 1), row i of (★) reads

  d_i X_i + (1 + δ)(S - X_i) - (ε + δ) X_{π(i)} = θ.

Rows 0 and 2 subtract to ε(X_0 - X_2) = 0, so X_2 = X_0. Rows 1 and 2 subtract
to δX_2 = (δ - p)X_1, so X_1 = δX_0/(δ - p) (δ - p > 0). Rows 3 and 2 subtract
to

  δX_3 = (ε + 2δ)X_0 - (ε + δ)X_1 = X_0 [(ε + 2δ) - (ε + δ)δ/(δ - p)].

The bracket is positive if and only if (ε + 2δ)(δ - p) > (ε + δ)δ, if and only
if δ² > p(2δ + ε).

If p ≥ δ²/(2δ + ε), every solution has X_3 ≤ 0 when X_0 > 0, so no solution of
(★) is positive and the composite is not permitted (this direction uses only
that I - W_C is invertible, which Lemma 1 needs). The range
[δ²/(2δ + ε), δ) contains one point, p* = δ²(2δ + 4 - ε)/(2δ² + 4δ + ε), where
D - Ŵ is singular; there (★) may have many solutions, but none is positive by
the same argument. I₂ has p = δ/2 < p*.

If p < δ²/(2δ + ε), row 2 together with the row differences above is
equivalent to (★). All four X_i have the sign of X_0, and row 2 gives
X_0[(1 + δ)κ - (2δ + ε)] = θ with κ = S/X_0 = (4δ + ε)/δ - ε/(δ - p). From
δ - p > δ(δ + ε)/(2δ + ε) we get κ > (4δ + 3ε)/(δ + ε) > 3, so
(1 + δ)κ > 3 + 3δ > 2δ + ε and X_0 > 0. Hence X > 0 and the composite is
permitted. ∎

p = 0 is the skeleton itself. Components with p < δ²/(2δ + ε) at vertex 1, for
example any clique (p < 0), keep the composite permitted.

## Theorem 5 (skeletons with at most three vertices)

If Ĥ has N ≤ 3 vertices and is permitted, and every component is permitted
(with I - W_i invertible), then the composite graph is permitted. So the
backward direction of Conjecture 5.8 holds for all skeletons with N ≤ 3.

*Proof.* By Lemmas 0 and 1 it is enough to show that for every
d ∈ (1 - ε, 1 + δ)^N the system (★) has a positive solution. Write
d_i = 1 - ε + a_i with a ∈ (0, L)^N, L = ε + δ. Let P_0(a) = det(D - Ŵ) and,
for each k, P_k(a) the determinant of D - Ŵ with column k replaced by 1. Each
P_k is multilinear in a (a_i occurs only in the diagonal entry i). A
multilinear function on the box equals the weighted average of its corner
values,

  P(a) = Σ_{v∈{0,1}^N} P(Lv) Π_i λ_i^{v_i} (1 - λ_i)^{1 - v_i},  λ_i = a_i/L,

with every weight strictly positive for a in the open box. So if there is a
sign σ ∈ {+1, -1} with σ P_k(Lv) ≥ 0 for every k and corner v, and for every k
some corner with σ P_k(Lv) > 0, then σ P_k(a) > 0 throughout the open box.
Then D - Ŵ is invertible and X_k = θ P_k(a)/P_0(a) > 0 by Cramer's rule.

For N = 1 there is nothing to prove. check.py (step 6) verifies the corner
condition for all 19 labelled permitted skeletons with N ≤ 3 (1 with N = 1,
2 with N = 2, 16 with N = 3), with the sign of every corner value certified
on the whole legal region: substituting δ = D and ε = Du/((1 + D)(1 + u)), a
bijection from (0, ∞)² onto the legal region, each corner value becomes a
rational function in (D, u) whose numerator and denominator have all
coefficients of one sign. Permitted motifs on at most 4 vertices do not depend
on the legal parameters (CGM Theorem 4.1), so the list of 19 is the same for
every legal choice. ∎

For N = 2 the argument is short by hand: the permitted skeletons are the
independent pair and the 2-clique, for which
X_1 = θ(d_2 - c)/(d_1 d_2 - c²) with c = 1 + δ or 1 - ε respectively; both
numerator and denominator have a fixed sign on the box.

## Corollary 6 (smallest counterexample)

At nondegenerate parameters (so every I - W_i is invertible), every
counterexample to the backward direction has at least 5 vertices, so
Theorem 3 is a smallest one. A counterexample needs N ≥ 4 skeleton vertices
(Theorem 5), and at least one component with two or more vertices (if every
component is a single vertex, G is Ĥ).

## Proposition 7 (all 4-vertex skeletons; computer-assisted, ε = 1/4, δ = 1/2)

At ε = 1/4, δ = 1/2 there are 38 isomorphism classes of permitted 4-vertex
skeletons. For 30 of them the corner condition of Theorem 5 holds (with the
corner signs certified on the whole legal region), so the backward direction
holds for those skeletons with any permitted components. For the other 8, a
composite with 5 vertices (one skeleton vertex replaced by I₂) is not
permitted, checked by solving the composite system directly (check.py,
step 7). So for N = 4 at these parameters the corner condition decides the
conjecture exactly, and every failure already appears with a single I₂.

## What is not proved

- Proposition 7 is a finite computation at one parameter point; the 8 failures
  are not checked symbolically for all parameters here (Theorem 3 is). The
  independent review (REVIEW.md) found that 7 of the 8 hold symbolically on the
  whole legal region; that check is not in check.py.
- For N ≥ 5 we give no classification. Lemma 1 reduces any instance to an
  N × N system; the corner condition is a sufficient test for a skeleton.
