# Proof

Notation as in [CLAIM.md](CLAIM.md). Patterns w₁, …, wₙ are distinct unit
vectors in ℝᵈ, f_β(x) = Σⱼ pⱼ(x) wⱼ with pⱼ(x) = exp(β⟨wⱼ, x⟩)/Σₖ exp(β⟨wₖ, x⟩).
J ⊂ [n] with |J| ≥ 2, P = conv{wⱼ : j ∈ J}, L = span(P − P) and m = d − dim L.
For an index set I, "I is separated" means Beise's condition: for every v in
conv{wᵢ : i ∈ I}, max_{i∈I} ⟨wᵢ, v⟩ > ⟨wₖ, v⟩ for every k ∉ I.

Throughout, c = c_J is the circumcenter of P: the orthogonal projection of 0
onto the affine hull aff P. Since every wⱼ is a unit vector, c ⊥ L and
|wⱼ − c|² = 1 − |c|² for all j ∈ J, so c is the unique point of aff P
equidistant from the vertices of P. Write vⱼ = wⱼ − c ∈ L.

The gauge of c is η_c = inf{t ≥ 0 : c ∈ b + t(P − b)} (b the vertex mean), so
c ∈ relint P exactly when η_c < 1, and then c ∈ relint P_η for every
η ∈ (η_c, 1).

## Summary

- **Lemma 2.** If every facet of P is separated, then c ∈ relint P.
- **Theorem 1.** If J is separated, then for every η ∈ (0, 1) there are
  ε₀ > 0, β₀ and K such that for 0 < ε ≤ ε₀ and β ≥ max(β₀, K log(1/ε)),
  f_β has at most one fixed point in P_η + εC. It has exactly one when
  c ∈ relint P_η, and none when c ∉ P_η.
- **Answer to target 36: Yes.** Under Beise's hypotheses, Lemma 2 gives
  η_c < 1, so every η ∈ (η_c, 1) with β(ε) = max(β₀, K log(1/ε)) (or any
  larger β(ε)) gives exactly one fixed point. No extra assumption is needed.
  For η < η_c the prism holds no fixed point at large β, so η can't be taken
  arbitrarily small.
- **Theorem 2.** That fixed point is a saddle of the energy with Morse index
  dim P: Df_β has exactly dim P eigenvalues above 1 (of order β) and the
  others below 1.
- **Theorem 3.** If every critical point of the distance function to the
  pattern set is nondegenerate, then for large β the fixed points of f_β in
  all of ℝᵈ are in bijection with those critical points, with matching
  indices.
- **Example.** A tetrahedron with c ∈ relint P but a facet that is not
  separated: Theorem 1 applies, Beise's hypothesis does not.

## Lemma 1 (reduction)

For x = c + y + z with y ∈ L, z ⊥ L and j ∈ J,

  ⟨wⱼ, x⟩ = |c|² + ⟨c, z⟩ + ⟨vⱼ, y⟩.

Proof: ⟨wⱼ, x⟩ = ⟨c + vⱼ, c + y + z⟩, and c ⊥ vⱼ, c ⊥ y, vⱼ ⊥ z. ∎

So the first two terms are common to all j ∈ J and cancel in the softmax
restricted to J. Let Φ(u) = log Σ_{j∈J} exp⟨vⱼ, u⟩ on L, let
τ(x) = Σ_{k∉J} pₖ(x), and let mₒ(x) = Σ_{k∉J} pₖwₖ/τ (any point of the hull of
the outside patterns if J = [n]). Then

  f_β(x) = c + (1 − τ)∇Φ(βy) + τ(mₒ − c),

and x = f_β(x) is equivalent to the pair

  (R1) y = (1 − τ)∇Φ(βy) + τ Π_L(mₒ − c),  (R2) z = τ Π_⊥(mₒ − c).

Standard facts about Φ: its Hessian is the covariance of the vⱼ under the
softmax weights, which is positive definite on L because the vⱼ affinely span
L; ∇Φ is a diffeomorphism from L onto relint(P − c); write G for its inverse
and u* = G(0) for the minimizer of Φ. G is smooth with DG = (∇²Φ ∘ G)⁻¹,
bounded on compact subsets of relint(P − c).

## Lemma 2 (facet separation puts c inside P)

If the index set of every facet of P is separated, then c ∈ relint P.

Proof. For x ∈ aff P, Lemma 1 with z = 0 gives ⟨wⱼ, x⟩ = |c|² + ⟨vⱼ, x − c⟩
for j ∈ J. Suppose c ∉ relint P and let x be the point of P nearest to c.

Case x ≠ c. Then x ∈ relbd P and ⟨p − x, x − c⟩ ≥ 0 for all p ∈ P, so the
vertices of P minimizing ⟨vⱼ, x − c⟩ are exactly those of the face
G = P ∩ {p : ⟨p − x, x − c⟩ = 0}, which contains x. G ≠ P because x − c is a
nonzero vector of L. Let k* ∈ J maximize ⟨v_k, x − c⟩; then k* is not a vertex
of G. The facets of P containing G intersect in G, so some facet F ⊇ G misses
k*. At x ∈ conv F we have ⟨w_{k*}, x⟩ ≥ ⟨wⱼ, x⟩ for every j ∈ F, so F is not
separated.

Case x = c, so c ∈ relbd P. All vertices of P are equidistant from c, so
⟨wⱼ, c⟩ = |c|² for every j ∈ J. Take a proper face containing c, a facet F
containing it and a vertex k ∈ J outside F: at c ∈ conv F the outside vertex
ties with F, so F is not separated.

Both cases contradict the hypothesis. ∎

## Theorem 1 (at most one, and exactly when c ∈ relint P_η)

Assume J is separated and fix η ∈ (0, 1).

**Step 0 (a uniform gap).** The function v ↦ max_{j∈J}⟨wⱼ, v⟩ − max_{k∉J}⟨wₖ, v⟩
is continuous and positive on the compact set P, so it is at least 2γ > 0
there. Moving v by z with |z| ≤ γ changes each inner product by at most γ. So
for ε ≤ ε₀ := γ and every x ∈ P_η + εC (whose ℓ¹ ball lies in the Euclidean
ball of radius ε), the gap at x is at least γ and

  τ(x) ≤ (n − |J|) e^{−βγ}.

The same bound holds with the β-derivatives: every entry of the Jacobian of
the outside weights is O(β τ), so x ↦ τ(x)(mₒ(x) − c) has Jacobian
O(β e^{−βγ}) on the prism.

**Step 1 (localization).** Let x = c + y + z be a fixed point in the prism.
From (R1), ∇Φ(βy) = (y − τa)/(1 − τ) with a = Π_L(mₒ − c), |a| ≤ 2. Since
c + y ∈ P_η, y ∈ P_η − c, and for β large (τ small) the right side lies in
P_{η'} − c with η' = (1 + η)/2, a compact subset of relint(P − c). Hence
βy ∈ G(P_{η'} − c), a bounded set: |y| ≤ M/β. Then the right side has norm
O(1/β), so |βy − u*| = |G(·) − G(0)| ≤ ‖DG‖·O(1/β) ≤ 1 for β ≥ β₁. From (R2),
|z| ≤ 2τ.

**Step 2 (contraction).** Put u = βy and define on
D = {(u, z) : u ∈ L, |u − u*| ≤ 1, z ⊥ L, |z| ≤ ρ} the map

  T(u, z) = ( G((u/β − τa)/(1 − τ)), τ Π_⊥(mₒ − c) ),

with τ, a, mₒ evaluated at x = c + u/β + z. Fixed points of T in D are
exactly fixed points of f_β at the corresponding x. By Step 0, the Jacobian
blocks are ∂_uT_u = O(1/β), ∂_zT_u = O(β e^{−βγ}), ∂_uT_z = O(e^{−βγ}) and
∂_zT_z = O(β e^{−βγ}), and T maps D into D once O(1/β) ≤ 1 and 2τ ≤ ρ. So for
β ≥ β₂ (independent of ε) T is a contraction of D in the norm
max(|u|, |z|), with a unique fixed point.

**Step 3 (putting it together).** Take ρ = ε/√m. By Step 1 every fixed point
in the prism lies in D once β ≥ β₁ and 2(n − |J|)e^{−βγ} ≤ ρ, that is
β ≥ K log(1/ε) + const. Hence at most one. If c ∈ relint P_η, then for
β ≥ β₃ (depending on the distance from c to relbd P_η) the points
x = c + u/β + z with (u, z) ∈ D lie in P_η + εC, so the unique fixed point of T
is a fixed point of f_β in the prism: exactly one. If c ∉ P_η, then Step 1
puts c + y within M/β of c, which is outside the closed set P_η once β is
large: none. Take β₀ = max(β₁, β₂, β₃). ∎

The boundary case c ∈ relbd P_η is not decided here; it does not arise for
the target, where η may be chosen in (η_c, 1).

## Theorem 2 (index)

At the fixed point of Theorem 1, Df_β(x) = β S with S = Cov_p(w), the
covariance of the patterns under the softmax weights. Decompose
S = (1 − τ)∇²Φ(u) + E, where ∇²Φ(u) is the covariance of the vⱼ under the
J-weights (supported on L) and |E| ≤ 8τ. On L, ∇²Φ(u) ≥ λ₀ > 0 uniformly for
|u − u*| ≤ 1. By Weyl's inequality βS has dim L eigenvalues at least
β((1 − τ)λ₀ − 8τ) > 1 and d − dim L eigenvalues at most 8βτ < 1, for β large.
Since ∇E_β(x) = x − f_β(x) and ∇²E_β = I − βS, the fixed point is a
nondegenerate critical point of E_β of Morse index dim P, and Jacobian
eigenvalues greater than 1 make it unstable for the iteration and for the
gradient flow (Beise's instability, with the exact count). ∎

## Theorem 3 (global count)

Call A ⊂ [n] critical if c_A (the projection of 0 onto aff{wₐ : a ∈ A}) lies
in conv{wₐ : a ∈ A} and the set of patterns nearest to c_A is exactly A.
These c_A are the critical points of x ↦ minⱼ |x − wⱼ| in the classical
sense (Grove; Lieutier; Edelsbrunner), and the limit energy
½(minⱼ |x − wⱼ|² − 1) has the same ones. Call c_A nondegenerate if moreover
c_A ∈ relint conv{wₐ : a ∈ A}.

**Theorem 3.** If every critical point is nondegenerate, there is β* such
that for β ≥ β* the fixed points of f_β in ℝᵈ are in bijection with the
critical sets A, the fixed point for A lies within O(1/β) of c_A, and its
Morse index is dim conv{wₐ : a ∈ A}.

Proof. Local part: around a nondegenerate c_A take a small ball B in which A
is strictly nearest (a gap γ > 0, by continuity). Steps 0 to 3 of Theorem 1
run unchanged with P replaced by conv W_A and the prism by B, using that a
neighbourhood of c_A is a compact subset of relint conv W_A. So B contains
exactly one fixed point for large β, of index dim conv W_A by Theorem 2.
Global part: suppose fixed points xₘ of f_{βₘ}, βₘ → ∞, stay outside the
union of these balls. They lie in the unit ball; pass to a limit x̄ and let A
be the nearest set at x̄. The weights outside A decay exponentially, so
x̄ = lim f_{βₘ}(xₘ) ∈ conv W_A, and ⟨wₐ, x̄⟩ is the same for all a ∈ A, so x̄ is
the point of aff W_A equidistant from W_A, namely c_A. So A is critical and
xₘ eventually enters its ball: a contradiction. ∎

For one pattern set, A = {j} gives the stable fixed points near each wⱼ, and
the larger critical sets give the saddles. Since E_β is then a coercive Morse
function on ℝᵈ, Σ_A (−1)^{dim conv W_A} = χ(ℝᵈ) = 1.

## Example: Beise's facet hypothesis is strictly stronger than c ∈ relint P

W = (1/5)·[[4, 0, 3], [−4, 0, 3], [0, 3, 4], [0, −1.4, −4.8]] (four unit
vectors, J = all four, so J is separated vacuously). Its circumcenter has
barycentric coordinates (0.2, 0.2, 0.1909, 0.4091), all positive, so
c ∈ relint P and Theorem 1 gives a unique fixed point in every prism with
η ∈ (η_c, 1). But at y = (w₁ + w₂)/2, on the facet {w₁, w₂, w₄}, the
fourth-vertex inner product beats every facet vertex by 0.12, so that facet
is not separated and Beise's Theorem 3.1 does not apply. check.py (S1) checks
both numbers.

## What stays open

- Degenerate critical points: c_A on the relative boundary of conv W_A, or
  extra patterns tied at c_A. Then the local count can change with β, and
  Theorem 3 says nothing.
- The boundary case c ∈ relbd P_η of Theorem 1.
- Explicit constants. The proof gives β(ε) = O(log(1/ε)) with constants
  depending on γ, the conditioning of ∇²Φ near u*, and the distance from c to
  relbd P_η, but they are not computed.
