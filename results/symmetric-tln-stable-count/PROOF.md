# Proof: bounds on the number of stable memories of a symmetric TLN

## Setting

Take ẋ = −x + [Wx + 1]₊ on ℝⁿ₊ with W = Wᵀ and Wᵢᵢ = 0, and put A = I − W.
So A is symmetric with unit diagonal, and Aᵢⱼ = −Wᵢⱼ for i ≠ j. Write
g(x) = Ax − 1 and E(x) = ½ xᵀAx − 1ᵀx, so g = ∇E. A *stable support* is the
support of an asymptotically stable equilibrium, A(W) is the family of stable
supports, and M(n) = max_W |A(W)|.

For a support σ write A_σ for the principal block and, when A_σ is invertible,
x^σ for the vector with x^σ_σ = A_σ⁻¹1 and zeros elsewhere. Its *slack* at
k ∉ σ is s_k = (Ax^σ)_k − 1.

**Results.**

1. Lemma 2 (three-facet rule): no window U contains three stable supports of
   size |U| − 1. This is the TLN form of Vickers and Cannings' "no triangles"
   exclusion rule for ESSs; we give a self-contained proof.
2. Lemma 3 (co-neighbour rule): if {a, b} and {a, c} are stable supports, then
   W_bc ≤ −1, and no stable support contains both b and c. We did not find
   this rule in the literature we read. It uses the zero diagonal and the
   uniform drive, and it is not among the known exclusion rules for general
   games.
3. Theorem 1: M(4) = 4 and M(5) = 6. The value 6 for n = 5 appears in the ESS
   literature, but only with gaps (see NOVELTY.md). Here it has a complete
   proof for this model.
4. Theorem 2: for every n ≥ 2, M(n) ≤ L(n) ≤ 2(2ⁿ⁺¹ − n − 3)/(n + 1) < 2ⁿ⁺²/(n + 1).
   L(n) is below the Sperner bound C(n, ⌊n/2⌋) for n = 4 and every n ≥ 6, and
   L(n)/C(n, ⌊n/2⌋) = O(n^{−1/2}).
5. Theorem 3: 9 ≤ M(6) ≤ 11 and 14 ≤ M(7) ≤ 21, against Sperner's 20 and 35.

The exact value of M(n) for n ≥ 6 stays open.

## Lemma 1 (what a stable support must satisfy)

(a) Along any solution in ℝⁿ₊, dE/dt = Σᵢ gᵢẋᵢ ≤ 0, with equality only where
ẋ = 0.

(b) Every asymptotically stable equilibrium x* is a strict local minimum of E
on ℝⁿ₊.

(c) If σ is a stable support, then condition N(σ) holds: A_σ is positive
definite, x^σ_σ > 0 and every slack s_k (k ∉ σ) is ≥ 0. The equilibrium is
x^σ.

(d) Conversely, if A_σ is positive definite, x^σ_σ > 0 and every slack is
> 0, then σ is a stable support.

(e) If σ ⊆ U and N(σ) holds for A, then N(σ) holds for A_U, the network
restricted to the neurons in U.

*Proof.*

(a) Fix i and write ẋᵢ = −xᵢ + [xᵢ − gᵢ]₊ (because (Wx + 1)ᵢ = xᵢ − gᵢ).
- If xᵢ − gᵢ ≥ 0, then ẋᵢ = −gᵢ, so gᵢẋᵢ = −gᵢ² ≤ 0, and equality means
  ẋᵢ = 0.
- If xᵢ < gᵢ, then ẋᵢ = −xᵢ and gᵢ > xᵢ ≥ 0, so gᵢẋᵢ = −gᵢxᵢ ≤ 0. Equality
  forces xᵢ = 0, hence ẋᵢ = 0.

(b) The orthant is forward invariant, since ẋᵢ ≥ 0 whenever xᵢ = 0. Suppose
x* is not a strict local minimum. Then there are points y ≠ x* arbitrarily
close to x* with E(y) ≤ E(x*). Take such a y inside the basin of x*. Its
solution tends to x*, and E is nonincreasing along it, so E ≡ E(x*) along the
solution. By (a), ẋ ≡ 0, so y is an equilibrium; since its solution tends to
x*, y = x*, which is a contradiction.

(c) An equilibrium has xᵢ = [xᵢ − gᵢ]₊ for each i.
- For i ∈ σ (xᵢ > 0) this gives gᵢ = 0.
- For k ∉ σ it gives 0 = [−g_k]₊, so g_k = s_k ≥ 0.

On the relatively open face {x_σ > 0, x_k = 0 for k ∉ σ}, E is a quadratic
with Hessian A_σ and zero gradient at x*. A quadratic has a strict local
minimum at a critical point only if its Hessian is positive definite. So A_σ
is positive definite, x*_σ = A_σ⁻¹1, and x* = x^σ.

(d) Near x^σ, we have (Wx + 1)ᵢ = xᵢ − gᵢ, which is close to x^σᵢ > 0 for
i ∈ σ and close to −s_k < 0 for k ∉ σ. So the dynamics there is ẋ_σ = 1 −
A_σ x_σ − A_{σ,σᶜ} x_{σᶜ}, ẋ_{σᶜ} = −x_{σᶜ}. This is linear with a block
triangular Jacobian whose eigenvalues are those of −A_σ and −1, all
negative. ∎

(e) N(σ) refers only to A_σ and to slacks at neurons outside σ, and those
inside U are among them. ∎

Curto and Morrison's antichain theorem follows: if σ ⊊ τ both satisfy N,
then E restricted to ℝ^τ₊ is strictly convex (A_τ is positive definite).
Both x^σ and x^τ satisfy its first-order (KKT) conditions, so both are its
unique minimizer, which is impossible. All bounds below use only N, so they
also cover degenerate equilibria, where some slack is zero.

## Lemma 2 (three-facet rule)

*For any window U with |U| = m ≥ 3, at most two of the sets U − a (a ∈ U)
are stable supports.*

*Proof.* Suppose U − a, U − b, U − c are stable. By Lemma 1(e), N holds for
each of them in the network A_U. We work there and write xᵃ, xᵇ, xᶜ for the
three equilibria; xᵃ has support U − a.

**Case 1: A_U is positive semidefinite.** Then E_U is convex. Each xᵃ
satisfies the KKT conditions, so each is a global minimizer. The set of
minimizers is convex, so E is constant on the segment from xᵃ to xᵇ. Hence
dᵀA_U d = 0 for d = xᵃ − xᵇ, and therefore A_U d = 0. At xᵇ, the gradient
vanishes on U − b, so (A_U xᵇ)_a = 1. Then s_a = (A_U xᵃ)_a − 1 =
(A_U xᵇ)_a − 1 = 0. The same holds for every pair, so all three points solve
A_U x = 1.

A_{U−a} is positive definite, so A_U has rank ≥ m − 1. The solution set of
A_U x = 1 is therefore a point or a line, x(t) = xᵃ + t d.
- A point contradicts the three supports being different.
- On a line, each coordinate is affine in t, and {t : x(t) ≥ 0} is an
  interval. Coordinate a vanishes at the parameter t_a of xᵃ, but it is
  positive at xᵇ. An affine function that is ≥ 0 on an interval and vanishes
  at an interior point is identically zero, so t_a is an endpoint. The same
  holds for t_b and t_c. Three distinct parameters cannot all be endpoints of
  one interval.

**Case 2: A_U is not positive semidefinite.** Its principal block A_{U−a}
(size m − 1) is positive definite, so by Cauchy interlacing A_U has exactly
one negative eigenvalue. So det A_U < 0, and G = A_U⁻¹ exists.

Jacobi's complementary-minor identity, det G_I = det A_{U∖I} / det A_U, gives:
- G_aa = det A_{U−a}/det A_U < 0. Write G_aa = −α, G_bb = −β, G_cc = −γ with
  α, β, γ > 0.
- For I = {a, b}, A_{U∖{a,b}} is a principal block of A_{U−a}, so its
  determinant is positive (it is 1 when the block is empty). Hence det G_{ab}
  < 0, that is, αβ < G_ab². In the same way, αγ < G_ac² and βγ < G_bc².
- For I = {a, b, c}, det G_{abc} < 0, using det A_∅ = 1 when m = 3.

The equilibrium xᵃ has gradient zero on U − a and slack s_a ≥ 0 at a. So
A_U xᵃ = 1 + s_a e_a, and xᵃ = z + s_a G e_a with z = G1.
- Since xᵃ_a = 0, z_a = s_a α.
- Since b and c lie in the support of xᵃ, xᵃ_b = z_b + s_a G_ab > 0 and
  xᵃ_c > 0.

Substituting z_b = s_b β gives six inequalities, for example s_aα + s_b G_ab
> 0 and s_bβ + s_a G_ab > 0.

*Step 1 (G_ab > 0).* Suppose G_ab ≤ 0. Then s_b(−G_ab) < s_aα and s_a(−G_ab)
< s_bβ, with both left sides ≥ 0. Multiplying gives s_a s_b G_ab² <
s_a s_b αβ. But s_a s_b (G_ab² − αβ) ≥ 0, which is a contradiction. (If
s_a s_b = 0 the product inequality reads 0 < 0.) So G_ab > 0, and likewise
G_ac > 0 and G_bc > 0.

*Step 2.* With p, q, r = G_ab, G_ac, G_bc > 0,

det G_{abc} = −αβγ + 2pqr + αr² + βq² + γp² > γ(p² − αβ) > 0,

which contradicts det G_{abc} < 0. ∎

Lean checks Steps 1 and 2 (`NeuroConjectures.SymmetricTLNStable.offdiag_pos`,
`det3_pos`, `no_three_facets`); see FORMALIZATION.md.

**Counting form.** Each (k+1)-set contains at most two stable k-sets, and each
k-set lies in n − k of the (k+1)-sets. Let F_k be the stable supports of size
k. For 1 ≤ k ≤ n − 1, double counting gives

|F_k|(n − k) ≤ 2 C(n, k+1), that is, |F_k| ≤ 2 C(n, k)/(k + 1).    (★)

## Lemma 3 (co-neighbour rule)

*If {a, b} and {a, c} (b ≠ c) are stable supports, then A_bc ≥ 1, that is,
W_bc ≤ −1. Hence no stable support contains both b and c.*

*Proof.* For σ = {a, b}, the block [[1, A_ab], [A_ab, 1]] is positive
definite, so |A_ab| < 1. Then x^σ_a = x^σ_b = 1/(1 + A_ab) > 0, and the slack
at c gives (A_ca + A_cb)/(1 + A_ab) ≥ 1, that is, A_ca + A_cb ≥ 1 + A_ab. For
{a, c} the slack at b gives A_ba + A_bc ≥ 1 + A_ac. Adding the two and using
symmetry gives 2A_bc ≥ 2. A stable support containing b and c has a positive
definite block, so its 2 × 2 principal block on {b, c} is positive definite.
That would need A_bc² < 1. ∎

The unit diagonal and the uniform drive matter here. The pattern {01, 02, 123}
("2e + f") is not among the n = 4 exclusions that Vickers and Cannings list
for general games. Lemma 3 rules it out, which is why the
zero-diagonal maximum at n = 5 is smaller than the bound that rule T alone
gives (Theorem 1). Lean checks the lemma (`co_neighbour`,
`no_support_contains_pair`).

## Theorem 1. M(4) = 4 and M(5) = 6

**Upper bounds.** A(W) is an antichain of nonempty subsets of [n] that
satisfies rule T (Lemma 2: no set U contains three members of size |U| − 1)
and rule L2 (Lemma 3: if {a,b} and {a,c} are members, no member contains
{b,c}). An exhaustive branch-and-bound search over all such families
(check.py, `max_family`) finds:
- maximum size 4 for n = 4;
- maximum size 6 for n = 5;
- maximum 7 at n = 5 with rule T alone, attained by {01, 02, 03, 14, 24, 34,
  123}, which Lemma 3 excludes.

The search branches on every subset in order and prunes only when the
remaining subsets cannot beat the best family found, so it is complete.

**Constructions.**
- n = 4: A_ij = 2 for all i ≠ j makes all four singletons stable.
- n = 5: split [5] into {0,1} and {2,3,4}. Put A_ij = 0 across the parts and
  A_ij = 2 inside a part (W ∈ {0, −2}). Each cross pair {i, j} has x = (1, 1)
  and slack 2 + 0 − 1 = 1 > 0 at every other neuron. Exact arithmetic in
  check.py confirms these six are exactly the stable supports. ∎

## Theorem 2. A bound below Sperner for every n ≥ 6

For n ≥ 2 let L(n) be the optimum of the linear program

  maximize Σ_{k=1}^{n−1} f_k subject to 0 ≤ f_k ≤ min(C(n,k), 2C(n,k)/(k+1))
  and Σ_{k=1}^{n−1} f_k / C(n,k) ≤ 1.

*Then, for n ≥ 2, M(n) ≤ L(n) ≤ 2(2ⁿ⁺¹ − n − 3)/(n + 1) < 2ⁿ⁺²/(n + 1).
Moreover L(n) < C(n, ⌊n/2⌋) for n = 4 and every n ≥ 6, and
L(n)/C(n, ⌊n/2⌋) → 0.*

*Proof.*

If [n] is a stable support, it is the only one (antichain), so |A(W)| = 1 ≤
L(n), since f_1 = 1 is feasible. Otherwise the family sizes f_k = |F_k|
(1 ≤ k ≤ n − 1) are feasible:
- the caps come from (★) and the trivial f_k ≤ C(n,k);
- the last constraint is the LYM inequality, which holds for every antichain.

Dropping the LYM constraint gives

L(n) ≤ Σ_{k=1}^{n−1} 2C(n,k)/(k+1) = (2/(n+1)) Σ_{j=2}^{n} C(n+1, j) =
2(2ⁿ⁺¹ − n − 3)/(n + 1).

The inequality L(n) < C(n, ⌊n/2⌋) is checked in exact rational arithmetic
for 6 ≤ n ≤ 200 and n = 4 (check.py; the LP is a fractional knapsack, solved
greedily, largest C(n, k) first). For n ≥ 32 it follows from the closed form:
- C(2m, m) ≥ 4ᵐ/(2√m), and C(2m+1, m) = C(2m+2, m+1)/2, so
  C(n, ⌊n/2⌋) ≥ 2ⁿ/√(2(n+1)) for every n;
- 2ⁿ⁺²/(n+1) < 2ⁿ/√(2(n+1)) exactly when n + 1 > 32.

The same comparison gives L(n)/C(n, ⌊n/2⌋) ≤ 4√2/√(n+1). ∎

The LP values are 5, 10, 17, 33, 61, 114 and 224 for n = 4, …, 10 (rounded
down), against Sperner's 6, 10, 20, 35, 70, 126 and 252. This improves
Sperner only by a polynomial factor, so the growth rate γ = lim M(n)^{1/n} is
still only known to lie in [15120^{1/24}, 2] ≈ [1.4933, 2].

## Theorem 3. 9 ≤ M(6) ≤ 11 and 14 ≤ M(7) ≤ 21

**Upper bounds.** These are the maximum sizes of antichains obeying rules T
and L2, found by the exhaustive search (n = 6, full mode of check.py) and by
an integer program with one binary variable per subset (n = 6 and 7, HiGHS
via scipy, solved to proven optimality; check.py full mode). For n = 6 the
search and the integer program agree.

One maximal family for n = 6 is {01, 23, 45} together with the eight
transversal triples {0 or 1, 2 or 3, 4 or 5}. Adding the "e + 2f" exclusion
rule from Vickers and Cannings' n = 4 classification (cited, not reproved
here; in a 4-set U, not all of U − a, U − b and {a, b}) does not lower either
bound: the integer program still reaches 11 and 21 (check.py full mode).

**Lower bounds.**
- n = 6: K₃,₃ pairs (A_ij = 0 across parts, 2 inside) give 9.
- n = 7: the zero-diagonal circulant payoff with distances (1, 2, 3) ↦ (1,
  5, 8) gives 14 stable triples (Bomze and Schachinger's example).

check.py verifies both exactly in rational arithmetic, with A = (cJ − B)/c,
c = 122. In scratch runs that are not part of check.py, simulated annealing
over 6-neuron networks (three seeds) found no network with more than 9
stable supports, and a penalty-function local search found no realization
of two 11-member families allowed by the rules. These are numerical
observations, not proofs.

## What stays open

- The exact M(6) ∈ {9, 10, 11} and M(7) ∈ [14, 21].
- Whether M(n)/C(n, ⌊n/2⌋) decays faster than n^{−1/2}.
- The exponential rate γ.
