# Proof

Feedback alignment (FA) on wide deep ReLU networks in the neural tangent
kernel (NTK) parametrization, trained by FA gradient flow on squared loss.

- **Theorem A** (convergence). For each fixed depth L, at width polynomial
  in n, 1/λ and 1/λ₀ (with a factor C^L, so exponential in L), FA drives the
  training loss to zero at exponential rate λ = λ_min(K^(L)), and the
  training error follows the readout-only kernel flow ė = −K^(L) e up to
  O(m^(−1/6)) (logarithms and data constants aside). λ itself shrinks as L
  grows, because ReLU NNGP correlations tend to 1 with depth.
- **Theorem B** (the hidden layers do nothing). If the readout layer is
  frozen and FA trains only the hidden layers, the training error moves by
  at most γ/2 times its initial size for all times up to T, so the loss
  stays between (1 − γ) and (1 + γ)² times its initial value, once the width
  is polynomially large in T and 1/γ. Backpropagation with a frozen readout
  is known to reach zero loss in wide networks (a cited contrast, under
  somewhat different hypotheses), so in this regime FA reaches zero loss
  only through the readout layer.

Theorem B makes rigorous, at finite width, the lazy-limit picture of Bordelon
and Pehlevan (arXiv:2210.02157), who found non-rigorously that FA does its
task-relevant learning in the last layer.

Throughout, C denotes an absolute constant (it does not depend on m, n, L, d,
δ or the data); its value may change from line to line. C^L is that constant
to the power L.

## 1. Setting

**Data.** Inputs x₁, ..., xₙ ∈ ℝ^d with ‖xᵢ‖ = 1, labels yᵢ with |yᵢ| ≤ 1.

**Network.** Depth L ≥ 1 hidden layers of width m, so L + 1 weight layers
(L ≥ 2 is the case of the conjecture: three or more layers). With
σ(z) = √2·max(z, 0) applied coordinatewise,

    h₁(x) = W₁ x,        x_l = σ(h_l),
    h_(l+1)(x) = W_(l+1) x_l(x) / √m   (1 ≤ l < L),
    f(x) = vᵀ x_L(x) / √m,

with W₁ ∈ ℝ^(m×d), W₂, ..., W_L ∈ ℝ^(m×m), v ∈ ℝ^m.

**Initialization.** All entries of W₁(0), ..., W_L(0), v(0) and of the
feedback weights B₂, ..., B_L ∈ ℝ^(m×m) and b ∈ ℝ^m are independent standard
Gaussians. The feedback weights are fixed forever.

**Backward signals.** Write D_l(x) for the m × m diagonal matrix of
derivatives σ′(h_l(x)) (entries √2 or 0; see below for h = 0). The true
backward signal δ_l = ∂f/∂h_l and the FA signal δ̃_l are

    δ_L = D_L v / √m,          δ_l = D_l W_(l+1)ᵀ δ_(l+1) / √m,
    δ̃_L = D_L b / √m,          δ̃_l = D_l B_(l+1) δ̃_(l+1) / √m.

FA replaces every transposed forward matrix in the backward pass by a fixed
random matrix: vᵀ by bᵀ and W_(l+1)ᵀ by B_(l+1).

**FA gradient flow.** With errors eᵢ = f(xᵢ) − yᵢ, loss ℓ = ½‖e‖² and
x₀(x) := x,

    v̇ = −Σᵢ eᵢ x_L(xᵢ) / √m,
    Ẇ₁ = −Σᵢ eᵢ δ̃₁(xᵢ) xᵢᵀ,
    Ẇ_l = −Σᵢ eᵢ δ̃_l(xᵢ) x_(l−1)(xᵢ)ᵀ / √m   (2 ≤ l ≤ L).

The readout update is the true gradient; the hidden-layer updates use δ̃ in
place of δ. Replacing δ̃ by δ gives backpropagation gradient flow.

**Solution concept.** The right-hand side is discontinuous where some
h_(l,k)(xᵢ) = 0. Call a diagonal pattern D = (D_l(xᵢ))_(l,i) *admissible* at
parameters θ if its entry at (l, i, k) is √2 when h_(l,k)(xᵢ) > 0, 0 when
h_(l,k)(xᵢ) < 0, and any value in [0, √2] when h_(l,k)(xᵢ) = 0. Let F_D(θ) be
the FA velocity above computed with pattern D. An *FA trajectory* is an
absolutely continuous θ(t) with

    θ̇(t) ∈ Φ(θ(t)) := conv{ F_D(θ(t)) : D admissible at θ(t) }   for a.e. t.

This covers the ODE with any fixed convention for σ′(0) in [0, √2] and its
Filippov solutions. Φ has nonempty compact convex values, is locally bounded,
and has closed graph (an admissible pattern at nearby parameters is
admissible at the limit, and F_D(θ) is continuous in (D, θ)), so it is upper
semicontinuous; local solutions exist and a solution can be continued as long
as it stays bounded (Aubin and Cellina, *Differential Inclusions*, 1984,
Chapter 2). The theorems below hold for every FA trajectory.

**Kernels.** Let κ₁(ρ) = (√(1 − ρ²) + (π − arccos ρ) ρ)/π on [−1, 1]; for
(u, w) Gaussian with unit variances and correlation ρ, E[σ(u)σ(w)] = κ₁(ρ).
Define K^(1)_ij = κ₁(⟨xᵢ, xⱼ⟩) and K^(l+1)_ij = κ₁(K^(l)_ij); K^(l)_ii = 1.
K^(l) is the infinite-width Gram matrix of layer l (the NNGP kernel). Set

    λ := λ_min(K^(L)),     λ₀ := min_(1 ≤ l ≤ L−1) λ_min(K^(l))   (λ₀ := 1 if L = 1).

Since the diagonal of K^(l) is 1, λ ≤ 1 and λ₀ ≤ 1.

**Proposition 0.** If d ≥ 3 and no two inputs are parallel (xᵢ ≠ ±xⱼ for
i ≠ j), then λ_min(K^(l)) > 0 for every l ≥ 1.

*Proof.* Expanding, κ₁(ρ) = 1/π + ρ/2 + (1/π)(√(1 − ρ²) + ρ arcsin ρ − 1), and
the coefficient of ρ^(2k) (k ≥ 1) in √(1 − ρ²) + ρ arcsin ρ is
binom(2k−2, k−1) 4^(1−k) (1/(2k−1) − 1/(2k)) > 0. So κ₁ has nonnegative
Taylor coefficients, a positive linear coefficient and infinitely many
positive even coefficients. Let F_l = κ₁ ∘ ... ∘ κ₁ (l times), so
K^(l)_ij = F_l(⟨xᵢ, xⱼ⟩). By induction F_l has nonnegative coefficients, a
positive linear coefficient (F_l′(0) = κ₁′(F_(l−1)(0)) F_(l−1)′(0) > 0, since
κ₁′(ρ) = (π − arccos ρ)/π > 0 for ρ > −1) and infinitely many positive even
coefficients; for l ≥ 2 the term a₂ F_(l−1)² of κ₁(F_(l−1)), with a₂ > 0 the
ρ² coefficient of κ₁, contains 2 a₂ (c ρ)(e_(2j) ρ^(2j)) for every positive
even coefficient e_(2j) of F_(l−1), so F_l has infinitely many positive odd
coefficients too. By Chen, Menegatto and Sun (Proc. AMS 131 (2003)
2733–2740), a power series with nonnegative coefficients is strictly positive
definite on S^(d−1), d ≥ 3, if and only if infinitely many even and
infinitely many odd coefficients are positive. Hence K^(l) is positive
definite for l ≥ 2 and distinct inputs. For l = 1, write F₁ = O + E with O
the odd part and E the even part. If cᵀ[E(⟨xᵢ, xⱼ⟩)]c = 0 for some c ≠ 0,
put weight cᵢ/2 on xᵢ and on −xᵢ (2n distinct points, since no two inputs
are parallel) and take any power series P with nonnegative coefficients whose
even part is E and which has infinitely many positive odd coefficients. Its
quadratic form at these weights is the E-form, cᵀ[E]c = 0, because the odd
part cancels between xⱼ and −xⱼ; that contradicts strict positive
definiteness of P. So [E(⟨xᵢ, xⱼ⟩)] is positive definite, and so is
K^(1) = [E(⟨xᵢ, xⱼ⟩)] + ½[⟨xᵢ, xⱼ⟩], the second term being positive
semidefinite.
∎

## 2. Statements

Let Λ := log(100 m n² L / δ). Width conditions below are implicit in m
through Λ and hold for all large m.

**Theorem A.** Let L ≥ 1, λ > 0 and λ₀ > 0. There is an absolute constant C
such that for δ ∈ (0, 1) and

    m ≥ C^L n¹¹ Λ⁴ λ₀^(−3) λ^(−8),

with probability at least 1 − δ over the initialization (forward and
feedback weights), every maximal FA trajectory (solutions of the
differential inclusion need not be unique) is defined on [0, ∞) and

1. ℓ(t) ≤ e^(−λt) ℓ(0) for all t ≥ 0, so the training loss goes to zero;
2. max_l ‖W_l(t) − W_l(0)‖_F and ‖v(t) − v(0)‖ stay below
   R* := C^L n √Λ / λ for all t;
3. ‖e(t) − e^(−K^(L) t) e(0)‖ ≤ (2ε_m/λ) e^(−λt/2) ‖e(0)‖ for all t ≥ 0, with
   ε_m := C^L n^(11/6) Λ^(2/3) λ^(−1/3) λ₀^(−1/2) m^(−1/6) ≤ λ/4.

Part 3 says that on the training set, FA follows gradient flow on the readout
alone with the NNGP kernel K^(L), not the NTK flow that backpropagation
follows (Jacot, Gabriel and Hongler 2018). With Proposition 0, the
hypotheses hold whenever d ≥ 3 and no two inputs are parallel.

**Theorem B.** Same setting, but v is held at v(0) and FA trains only
W₁, ..., W_L; only λ₀ > 0 is assumed. For T ≥ 1, γ ∈ (0, 1], δ ∈ (0, 1) and

    m ≥ C^L n¹¹ Λ⁴ T⁸ λ₀^(−3) γ^(−6),

with probability at least 1 − δ, every maximal such trajectory is defined
on [0, T] and satisfies ‖e(t) − e(0)‖ ≤ (γ/2)‖e(0)‖, hence
(1 − γ) ℓ(0) ≤ ℓ(t) ≤ (1 + γ)² ℓ(0), for all t ∈ [0, T].

So for every fixed T the frozen-readout FA loss at time T tends to ℓ(0) as
m → ∞; the time over which nothing happens grows like m^(1/8) up to
logarithms. Theorem B gives no limit as t → ∞ at fixed m, so it does not
show that frozen-readout FA fails forever. In contrast, backpropagation with
a frozen readout is gradient flow on the hidden layers, and in wide networks
it drives the loss to zero at a rate set by the hidden-layer NTK. This
contrast is cited, not proved here, and the cited results use somewhat
different hypotheses: Allen-Zhu, Li and Song (ICML 2019) treat gradient
descent on deep ReLU networks with a fixed output layer, a different scaling
and a data-separation assumption in place of λ₀ > 0; Du, Lee, Li, Wang and
Zhai (ICML 2019) need smooth activations. check.py shows both behaviours
numerically.

## 3. The error equation

**Lemma 1 (error dynamics).** Along an FA trajectory, e is absolutely
continuous and for a.e. t

    ė(t) = −(G(t) + H(t)) e(t),

    G_ij = ⟨x_L(xᵢ), x_L(xⱼ)⟩ / m,
    H_ij = Σ_(l=1)^L ⟨δ_l(xᵢ), δ̃′_l(xⱼ)⟩ q_(l−1)(i, j),
    q₀(i, j) = ⟨xᵢ, xⱼ⟩,   q_l(i, j) = ⟨x_l(xᵢ), x_l(xⱼ)⟩ / m,

where δ is computed with any admissible pattern (take σ′(0) = 0) and H is a
convex combination, over admissible patterns D, of the same expression with
δ̃′ = δ̃ computed with pattern D. Without the readout update (Theorem B) the
G term is absent.

*Proof.* Each coordinate t ↦ h_(l,k)(xᵢ, t) is absolutely continuous
(composition of the absolutely continuous θ with a locally Lipschitz map). An
absolutely continuous u has u′ = 0 a.e. on {u = 0}, and σ ∘ u vanishes there
too, so (σ ∘ u)′ = d·u′ a.e. for any choice d ∈ [0, √2] on {u = 0}. The
product rule then gives, a.e., ẋ_L = D_L ḣ_L,
ḣ_(l+1) = (Ẇ_(l+1) x_l + W_(l+1) ẋ_l)/√m and ḣ₁ = Ẇ₁ x, hence
ḟ(xᵢ) = v̇ᵀ x_L(xᵢ)/√m + Σ_l ⟨δ_l(xᵢ) x_(l−1)(xᵢ)ᵀ, Ẇ_l⟩ / √m (no 1/√m for
l = 1, where x₀ = x). Substituting θ̇ = Σ_p α_p F_(D_p)(θ) and using
⟨a bᵀ, c dᵀ⟩ = ⟨a, c⟩⟨b, d⟩ gives the formula. ∎

The proof of Theorem A shows that G stays near K^(L) and that H, though not
symmetric, stays small. G is the Gram matrix of the last-layer features and
does not involve the feedback weights.

## 4. The initialization

**Lemma 2 (good event).** With probability at least 1 − δ/2, once
m ≥ C^L Λ n² / min(λ, λ₀)²:

1. ‖W_l(0)‖, ‖B_l‖ ≤ 3√m for 2 ≤ l ≤ L, and ‖v(0)‖, ‖b‖ ≤ 2√m,
   ‖v(0)‖_∞, ‖b‖_∞ ≤ √(2Λ).
2. For all i, j and 1 ≤ l ≤ L, |q_l(i, j) − K^(l)_ij| ≤ C^L √(Λ/m) at t = 0;
   in particular q_l(i, i) ∈ [½, 3/2], ‖G(0) − K^(L)‖ ≤ λ/8 and
   λ_min([q_l(i, j)]_ij) ≥ λ₀/2 for l ≤ L − 1.
3. ‖h_l(xᵢ, 0)‖_∞ ≤ 2√Λ and ‖x_l(xᵢ, 0)‖_∞ ≤ 2√(2Λ) for all i, l.
4. |f(xᵢ, 0)| ≤ 2√Λ for all i, so ‖e(0)‖ ≤ 3√(nΛ).

*Proof.* (1) Gaussian matrix norm bound P(‖W‖ > 2√m + s) ≤ e^(−s²/2) with
s = √m, chi-square bounds and a union bound over 2m coordinates.
(2) Induction on l. Conditional on layer l − 1, the pairs
(h_(l,k)(xᵢ), h_(l,k)(xⱼ)), k = 1, ..., m, are i.i.d. Gaussian with
covariance [[q_(l−1)(i,i), q_(l−1)(i,j)], [q_(l−1)(i,j), q_(l−1)(j,j)]] (for
l = 1, the input Gram matrix). So q_l(i, j) is an average of m i.i.d.
sub-exponential variables σ(u)σ(w) with ψ₁-norm at most C while the
variances stay in [½, 3/2], and by Bernstein's inequality it is within
C√(Λ/m) of g(q_(l−1)(i,i), q_(l−1)(j,j), q_(l−1)(i,j)), where
g(a, b, c) = √(ab) κ₁(c/√(ab)) is E[σ(u)σ(w)] for that covariance. On
a, b ∈ [½, 3/2], ∂g/∂c = κ₁′(ρ) ∈ [0, 1] and
∂g/∂a = ½√(b/a) (κ₁(ρ) − ρκ₁′(ρ)) = ½√(b/a) √(1 − ρ²)/π ∈ [0, √3/(2π)], and
likewise ∂g/∂b; so |g(a, b, c) − g(1, 1, c′)| ≤ 2 max(|a − 1|, |b − 1|,
|c − c′|) along the segment, which stays in the convex set of covariance
matrices with diagonal in [½, 3/2]. As K^(l)_ij = g(1, 1, K^(l−1)_ij), the
error at most doubles per layer plus C√(Λ/m), which gives the bound and keeps
the diagonal in [½, 3/2] for m ≥ C^L Λ. The operator norm bounds follow from
‖M‖ ≤ n max_ij |M_ij|.
(3) Conditional on layer l − 1, h_(l,k)(xᵢ) ~ N(0, q_(l−1)(i, i)) with
variance at most 3/2; Gaussian tail and a union bound.
(4) Conditional on x_L, f(xᵢ, 0) ~ N(0, q_L(i, i)). ∎

**Lemma 3 (backward signals at initialization).** On the event of Lemma 2,
with further probability at least 1 − δ/4, for all i, j, l:

1. ‖δ_l(xᵢ, 0)‖, ‖δ̃_l(xᵢ, 0)‖ ≤ 3·5^(L−l) =: β_l;
2. |⟨δ_l(xᵢ, 0), δ̃_l(xⱼ, 0)⟩| ≤ C^L √(Λ/m);
3. the vectors g̃_(l,i) := B_(l+1) δ̃_(l+1)(xᵢ, 0)/√m and
   g_(l,i) := W_(l+1)(0)ᵀ δ_(l+1)(xᵢ, 0)/√m (1 ≤ l ≤ L − 1), and v(0)/√m and
   b/√m, all have sup-norm at most r_∞ := C^L √(nΛ/(λ₀ m)).

*Proof.* (1) ‖D‖ ≤ √2, ‖W/√m‖, ‖B/√m‖ ≤ 3 and ‖v/√m‖, ‖b/√m‖ ≤ 2, so each
step back multiplies the norm by at most 3√2 < 5.
(2) δ_l(xᵢ, 0) = M v(0)/√m with
M = D_l W_(l+1)ᵀ/√m ··· W_Lᵀ/√m D_L (patterns at xᵢ), and M, δ̃_l(xⱼ, 0) do
not depend on v(0). Conditional on everything except v(0), the inner product
is N(0, ‖Mᵀ δ̃_l(xⱼ, 0)‖²/m) with ‖Mᵀδ̃‖ ≤ (3√2)^(L−l) √2 β_l ≤ C^L.
(3) For g̃: B_(l+1) is independent of δ̃_(l+1)(xᵢ, 0) (which involves only
B_(l+2), ..., B_L, b and the forward patterns), so conditional on it the
entries of g̃ are N(0, ‖δ̃_(l+1)‖²/m). The bounds for v(0)/√m and b/√m are in
Lemma 2. For g, fix l and condition on W₁(0), ..., W_l(0). Let Π be the
orthogonal projection onto U = span{x_l(x₁, 0), ..., x_l(xₙ, 0)} and write
W = W_(l+1)(0). Then WΠ and W(I − Π) are independent Gaussian matrices, and
every δ_(l+1)(xⱼ, 0) is a function of WΠ (through h_(l+1)(xⱼ) =
WΠ x_l(xⱼ)/√m), W_(l+2), ..., W_L and v(0), so it is independent of
W(I − Π). Split g = (I − Π)Wᵀδ/√m + ΠWᵀδ/√m. Conditional on δ = δ_(l+1)(xᵢ, 0),
(I − Π)Wᵀδ/√m has the law of (I − Π)z with z ~ N(0, ‖δ‖²/m · I), so its
sup-norm is at most ‖z‖_∞ + ‖Πz‖ ≤ ‖δ‖ (√(2Λ) + √n + √(2Λ))/√m. The second
part u = ΠWᵀδ/√m lies in U with ‖u‖ ≤ 3‖δ‖; write u = Σⱼ cⱼ x_l(xⱼ, 0)/√m.
Then ‖u‖² = cᵀQc with Q = [q_l(j, j′)] and λ_min(Q) ≥ λ₀/2, so
‖c‖ ≤ 3‖δ‖ √(2/λ₀), and ‖u‖_∞ ≤ ‖c‖₁ max_j ‖x_l(xⱼ, 0)‖_∞/√m ≤
√n ‖c‖ 2√(2Λ)/√m ≤ C‖δ‖ √(nΛ/(λ₀ m)). ∎

## 5. Perturbation in a ball

Fix R > 0 with 10·8^L R ≤ √m and suppose that at time t,
‖W_l(t) − W_l(0)‖_F ≤ R for all l and ‖v(t) − v(0)‖ ≤ R. Write Δ for the
change of any quantity between times 0 and t.

**Lemma 4 (forward).** ‖Δh_l(xᵢ)‖ ≤ 8^l R and ‖Δx_l(xᵢ)‖ ≤ √2·8^l R for all
i, l. Hence |q_l(i, j)| ≤ 3 at time t, and ‖G(t) − G(0)‖ ≤ 6 n 8^L R/√m.

*Proof.* ‖Δh₁‖ = ‖ΔW₁ x‖ ≤ R. Since σ is √2-Lipschitz, ‖Δx_l‖ ≤ √2‖Δh_l‖,
and Δh_(l+1) = W_(l+1)(0)Δx_l/√m + ΔW_(l+1)(x_l(0) + Δx_l)/√m, so
‖Δh_(l+1)‖ ≤ 3√2‖Δh_l‖ + R(√(3/2) + √2 ‖Δh_l‖/√m) ≤ 4.25‖Δh_l‖ + 1.4R ≤
8^(l+1)R by induction (using ‖x_l(0)‖ ≤ √(3m/2) and ‖Δh_l‖ ≤ √m/10). The
bounds on q and G follow from Cauchy–Schwarz with
‖x_l(t)‖ ≤ √(3m/2) + √2·8^l R ≤ 1.37√m, so |q_l| ≤ 1.9. ∎

**Lemma 5 (few sign flips).** Let S_(l,i) = {k : |h_(l,k)(xᵢ, 0)| ≤
|Δh_(l,k)(xᵢ)|}. Every admissible pattern at time t agrees with D_l(xᵢ, 0)
outside S_(l,i), and with probability at least 1 − δ/8 over the
initialization (for this fixed R),

    |S_(l,i)| ≤ s(R) := 3 (8^L R)^(2/3) m^(2/3) + √(mΛ)   for all i, l.

*Proof.* If |Δh_k| < |h_k(0)| then h_k(t) has the sign of h_k(0) and is not
zero, so every admissible entry equals the one at time 0; h_k(0) ≠ 0 almost
surely. For τ > 0, S ⊆ {k : |h_k(0)| ≤ τ} ∪ {k : |Δh_k| > τ}, and the second
set has at most ‖Δh‖²/τ² ≤ (8^L R)²/τ² elements. Conditional on layer
l − 1, the h_(l,k)(xᵢ, 0) are i.i.d. N(0, s²) with s² ≥ ½, so
P(|h| ≤ τ) ≤ 2τ/(s√(2π)) ≤ 1.2τ and, by Hoeffding, the first set has at most
1.2τm + √(mΛ) elements. Take τ = (8^L R)^(2/3) m^(−1/3). ∎

**Lemma 6 (backward).** On the events of Lemmas 2, 3 and 5, if
ε(R) := C^L (√(s(R)) r_∞ + R/√m) ≤ 1, then for all i, l and every admissible
pattern at time t, ‖Δδ_l(xᵢ)‖ ≤ ε(R) and ‖Δδ̃_l(xᵢ)‖ ≤ ε(R).

*Proof.* For a diagonal E with entries in [−√2, √2] supported on S and a
vector g, ‖Eg‖ ≤ √2 √|S| ‖g‖_∞. At the top,
Δδ_L = (D_L(t) − D_L(0)) v(0)/√m + D_L(t) Δv/√m, so
‖Δδ_L‖ ≤ √2 √s r_∞ + √2 R/√m, and Δδ̃_L = (D_L(t) − D_L(0)) b/√m gives the
same bound. For l < L,

    Δδ_l = (D_l(t) − D_l(0)) g_(l,i) + D_l(t) [ΔW_(l+1)ᵀ δ_(l+1)(t) + W_(l+1)(0)ᵀ Δδ_(l+1)] / √m,
    Δδ̃_l = (D_l(t) − D_l(0)) g̃_(l,i) + D_l(t) B_(l+1) Δδ̃_(l+1) / √m,

so with ‖δ_(l+1)(t)‖ ≤ β_(l+1) + 1,
‖Δδ_l‖ ≤ √2√s r_∞ + √2 (β_(l+1) + 1) R/√m + 3√2 ‖Δδ_(l+1)‖, and the same
without the middle term for δ̃. Unrolling from l = L down, with
(3√2)^L β₁ ≤ C^L, gives the claim; the condition ε(R) ≤ 1 keeps
‖Δδ_(l+1)‖ ≤ 1 along the way. ∎

**Lemma 7 (H stays small).** Under the hypotheses of Lemma 6, every H in
Lemma 1 at time t satisfies

    ‖H(t)‖ ≤ n C^L (√(Λ/m) + ε(R)).

*Proof.* By Lemma 4, |q_(l−1)| ≤ 3. Write
⟨δ_l(t), δ̃_l(t)⟩ = ⟨δ_l(0), δ̃_l(0)⟩ + ⟨Δδ_l, δ̃_l(t)⟩ + ⟨δ_l(0), Δδ̃_l⟩ and
use Lemma 3 (2) for the first term and Lemmas 3 (1) and 6 for the others:
|H_ij| ≤ 3L (C^L √(Λ/m) + 2(β₁ + 1) ε(R)). Then ‖H‖ ≤ n max |H_ij|, and the
bound passes to convex combinations. ∎

## 6. Proof of Theorem A

Work on the intersection of the events of Lemmas 2, 3 and 5, the last taken
with R = R* := 6 C₁^L n √Λ / λ, where C₁^L√n‖e‖ bounds the parameter speed
below; this has probability at least 1 − δ.

*Parameter speed.* By Lemmas 2–6 (with ε ≤ 1), at any time where the
parameters are within R* of initialization, ‖v̇‖ ≤ Σᵢ|eᵢ| ‖x_L(xᵢ)‖/√m ≤
2√n‖e‖ and ‖Ẇ_l‖_F ≤ Σᵢ |eᵢ| ‖δ̃_l(xᵢ)‖ ‖x_(l−1)(xᵢ)‖/√m ≤ C₁^L √n ‖e‖, for
every admissible pattern and hence for every element of Φ.

*Width.* The stated width gives: 10·8^L R* ≤ √m; Lemma 2's condition;
6n8^L R*/√m ≤ λ/8 (Lemma 4); and nC^L(√(Λ/m) + ε(R*)) ≤ λ/8 (Lemma 7). The
binding one is the last, through its term n C^L √(s(R*)) r_∞, which is at
most C^L n^(3/2) (R*)^(1/3) m^(−1/6) √(Λ/λ₀) + C^L n^(3/2) Λ^(3/4) λ₀^(−1/2)
m^(−1/4); with R* = C^L n√Λ/λ the first term is
C^L n^(11/6) Λ^(2/3) λ^(−1/3) λ₀^(−1/2) m^(−1/6), at most λ/16 when
m ≥ C^L n¹¹ Λ⁴ λ₀^(−3) λ^(−8). The other conditions need only
m ≥ C^L n⁶ Λ³ λ₀^(−2) λ^(−4), which this implies (λ, λ₀ ≤ 1).

*Bootstrap.* Let R(t) = max(max_l ‖W_l(t) − W_l(0)‖_F, ‖v(t) − v(0)‖),
continuous with R(0) = 0, and T = inf{t : R(t) ≥ R*}. On [0, T) the lemmas
apply with R = R*, so for a.e. t, by Lemma 1,

    d/dt ‖e‖² = −2 eᵀ(G + H) e ≤ −2 (λ_min(G(t)) − ‖H(t)‖) ‖e‖²
              ≤ −2 (λ − λ/8 − λ/8 − λ/8) ‖e‖² ≤ −λ ‖e‖²,

using λ_min(G(t)) ≥ λ_min(K^(L)) − ‖G(0) − K^(L)‖ − ‖G(t) − G(0)‖. Since
‖e‖² is absolutely continuous, ‖e(t)‖² ≤ e^(−λt)‖e(0)‖². Then
R(t) ≤ ∫₀^t C₁^L √n ‖e(s)‖ ds ≤ C₁^L √n ‖e(0)‖ (2/λ)(1 − e^(−λt/2)) <
R*(1 − e^(−λt/2)), using ‖e(0)‖ ≤ 3√(nΛ). If T were finite, continuity would
give R(T) = R* and R(T) < R*. (Here T is below the maximal existence time:
if that time were at most T, the solution would stay bounded before it and
could be continued.) So T = ∞, the trajectory exists for all time, and
parts 1 and 2 hold.

*Part 3.* Let E(t) = G(t) + H(t) − K^(L), so
‖E(t)‖ ≤ ‖G(0) − K^(L)‖ + ‖G(t) − G(0)‖ + ‖H(t)‖. Term by term: the first
two are at most C^L n² √Λ / (λ √m) (Lemma 2 and the bound on G(t) − G(0)
through R*/√m), and the third is at most the displayed binding term
C^L n^(11/6) Λ^(2/3) λ^(−1/3) λ₀^(−1/2) m^(−1/6) plus terms of order
m^(−1/4). The first two are below that binding term once
m ≥ C^L n^(1/2) λ^(−2), which the stated width implies, so ‖E(t)‖ ≤ ε_m
after enlarging C. With the constants exactly as written above the three
pieces sum to at most 3λ/8; the statement ε_m ≤ λ/4 also only needs a
larger C in the width condition. By Duhamel's
formula for ė = −K^(L) e − E e (valid for absolutely continuous e),

    e(t) − e^(−K t) e(0) = −∫₀^t e^(−K(t−s)) E(s) e(s) ds,

and ‖e^(−K(t−s))‖ ≤ e^(−λ(t−s)), ‖e(s)‖ ≤ e^(−λs/2)‖e(0)‖ give the bound
ε_m ‖e(0)‖ e^(−λt) ∫₀^t e^(λs/2) ds ≤ (2ε_m/λ) e^(−λt/2) ‖e(0)‖. ∎

## 7. Proof of Theorem B

Now v(t) = v(0) and Lemma 1 reads ė = −H e. Only Lemmas 2 (1), (3), (4),
the λ₀ part of (2), 3, 4, 5 and 6 are used, so λ is not needed. Let
R_T := 6 C₁^L n √Λ T and work on the events of Lemmas 2, 3 and 5 with
R = R_T. With h := n C^L (√(Λ/m) + ε(R_T)), the stated width gives
10·8^L R_T ≤ √m, ε(R_T) ≤ 1 and hT ≤ γ/4: the binding term of hT is
C^L n^(11/6) Λ^(2/3) T^(4/3) λ₀^(−1/2) m^(−1/6), at most γ/8 when
m ≥ C^L n¹¹ Λ⁴ T⁸ λ₀^(−3) γ^(−6), and the other terms need less.

Let T′ = inf{t ≤ T : R(t) ≥ R_T or ‖e(t)‖ ≥ 2‖e(0)‖}. On [0, T′),
‖H‖ ≤ h, so ‖e(t)‖ ≤ e^(ht)‖e(0)‖ ≤ e^(γ/4)‖e(0)‖ < 2‖e(0)‖ and
R(t) ≤ ∫₀^t C₁^L √n 2‖e(0)‖ ds ≤ 6 C₁^L n √Λ t < R_T for t < T. By
continuity neither condition is reached by time T, so the bounds hold on
[0, T]. There, ‖e(t) − e(0)‖ ≤ ∫₀^t ‖H‖ ‖e‖ ≤ 2hT‖e(0)‖ ≤ (γ/2)‖e(0)‖, so
(1 − γ) ℓ(0) ≤ (1 − γ/2)² ℓ(0) ≤ ℓ(t) ≤ (1 + γ/2)² ℓ(0) ≤ (1 + γ)² ℓ(0).

*Existence on [0, T].* The same continuation argument as for Theorem A
applies: while R(t) < R_T and ‖e(t)‖ < 2‖e(0)‖ the right-hand side of the
inclusion is bounded, so a maximal solution cannot end before reaching one
of these thresholds, and the argument above shows neither is reached by
time T. ∎

## 8. Remarks

1. **What the theorems do and do not cover.** They are about gradient flow
   in the NTK parametrization at polynomial width, the regime in which
   backpropagation is known to reach zero training loss. They say nothing
   about the mean-field or μP parametrizations, where the hidden layers move
   by order one, about standard parametrization with a learning rate tuned to
   width, about finite-step gradient descent, about narrow networks, or about
   frozen-readout FA beyond times of order m^(1/8). The width exponents are
   not optimized.
2. **Rate.** FA converges at rate λ_min(K^(L)); backpropagation in the same
   regime converges at rate λ_min of the NTK, which is K^(L) plus the
   hidden-layer kernels and so at least as large. Heuristically, the two
   trajectories on the training set then differ by order one, since FA
   follows the readout-only kernel flow (Theorem A part 3) and BP follows the
   NTK flow; this is not proved here, but check.py shows it numerically.
3. **Which layers are trained.** Theorem A's proof uses only that the readout
   is trained: if FA trains the readout and any subset of hidden layers, the
   same conclusion holds (drop the untrained layers' terms from H and from
   the parameter speed). Theorem B shows the readout cannot be dropped.
4. **Where randomness of the feedback enters.** The FA feedback weights
   matter in Lemma 3 (2) and (3): at initialization the true and FA backward
   signals are built from independent Gaussian vectors v(0) and b, so their
   inner products are of order m^(−1/2) (part 2), and the sup-norm bound on
   g̃ uses that B_(l+1) is independent of the forward weights (part 3). If b were correlated with
   v(0) (feedback partly aligned at the start), H would not vanish and the
   hidden layers would contribute; that case is not treated here.
