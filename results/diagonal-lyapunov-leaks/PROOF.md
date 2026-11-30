# Proof

## Setting

Let n ≥ 1, D = diag(d₁, …, dₙ) with every dᵢ > 0, W ∈ ℝⁿˣⁿ, u ∈ ℝⁿ, and

    ẋ = f(x) := −Dx + clip(Wx + u),      clip(s)ᵢ = min(1, max(0, sᵢ)),

on X = ∏ᵢ [0, 1/dᵢ]. Write A = W − D and suppose P = diag(p₁, …, pₙ) with
every pᵢ > 0 and

    M := −½ (PA + AᵀP) ≻ 0.

No relation between D and P, and no commutation of D with W, is assumed.

**Theorem.** For every u:

1. f has exactly one zero x* in X;
2. the function V of (2) below is C¹ on ℝⁿ, V ≥ 0 on X, V(x) = 0 for x ∈ X
   exactly when x = x*, and along every solution in X

       V̇ = −vᵀMv − Σᵢ pᵢdᵢ vᵢ(gᵢ − vᵢ) ≤ −vᵀMv ≤ 0,      v = f(x), g = Ax + u;   (1)

3. x* is Lyapunov stable relative to X, and every solution starting in X
   converges to x*.

So Conjecture 1 of Retnaraj et al. (arXiv:2604.16710) holds, for every
positive diagonal D. This is the clip (saturation) case of Conjecture 1
of Betteti et al. (arXiv:2512.05252); their general form, with any
activation meeting their Assumption 3, is not covered.

## Change of variables

Put y = Dx and g = Ax + u, so that Wx + u = y + g and

    ẋ = v,      vᵢ = clip(yᵢ + gᵢ) − yᵢ.

X is forward invariant: at xᵢ = 0 we have ẋᵢ = clip(·) ≥ 0, and at
xᵢ = 1/dᵢ we have ẋᵢ = clip(·) − 1 ≤ 0. Since f is globally Lipschitz,
solutions exist for all t ≥ 0 and are unique. On X every yᵢ lies in [0, 1].

**Lemma 1 (sign).** If yᵢ ∈ [0, 1] then vᵢ(gᵢ − vᵢ) ≥ 0.

*Proof.* If yᵢ + gᵢ ∈ [0, 1] then vᵢ = gᵢ and the product is 0. If
yᵢ + gᵢ < 0 then vᵢ = −yᵢ ≤ 0 and gᵢ − vᵢ = gᵢ + yᵢ < 0. If yᵢ + gᵢ > 1 then
vᵢ = 1 − yᵢ ≥ 0 and gᵢ − vᵢ = yᵢ + gᵢ − 1 > 0. ∎

In words: vᵢ is the projection of gᵢ onto the interval [−yᵢ, 1 − yᵢ], which
contains 0, so it has the sign of gᵢ and is no larger in size.

## The Lyapunov function

For real numbers γ and η let

    φ(γ, η) = max over z ∈ [0, 1] of  γ(z − η) − ½(z − η)².

The function z ↦ γ(z − η) − ½(z − η)² is strictly concave with unconstrained
maximizer z = η + γ, so the maximum over [0, 1] is attained only at
z* = clip(η + γ), and with w = z* − η = clip(η + γ) − η,

    φ(γ, η) = γw − ½w² = ½γ² − ½(η + γ − clip(η + γ))².

The last form shows φ is C¹, because s ↦ ½(s − clip(s))² is C¹ with
derivative s − clip(s). Its partial derivatives are

    ∂φ/∂γ = w,      ∂φ/∂η = −(γ − w).

(Directly: ∂/∂γ = γ − (η + γ − clip) = w and
∂/∂η = −(η + γ − clip) = −(γ − w). This is also Danskin's theorem, since the
maximizer is unique and the constraint set [0, 1] does not move.)

Define

    V(x) = Σᵢ pᵢ φ(gᵢ(x), yᵢ(x)) = Σᵢ pᵢ (gᵢvᵢ − ½vᵢ²).                (2)

This is a weighted form of Fukushima's regularized gap function for the box
[0, 1]ⁿ, written in the variable y.

**Lemma 2 (bounds).** On X, V(x) ≥ ½ Σᵢ pᵢvᵢ² ≥ 0, and V(x) = 0 exactly when
v = 0, that is, when f(x) = 0.

*Proof.* gᵢvᵢ − ½vᵢ² − ½vᵢ² = vᵢ(gᵢ − vᵢ) ≥ 0 by Lemma 1, so each term is at
least ½vᵢ². If v = 0 every term is 0. ∎

**Lemma 3 (derivative).** Along any solution, V̇ is given by (1).

*Proof.* By the chain rule and the partial derivatives above,

    V̇ = Σᵢ pᵢ (vᵢ ġᵢ − (gᵢ − vᵢ) ẏᵢ).

Here ġ = Aẋ = Av and ẏᵢ = dᵢẋᵢ = dᵢvᵢ. So

    V̇ = vᵀPAv − Σᵢ pᵢdᵢ vᵢ(gᵢ − vᵢ) = −vᵀMv − Σᵢ pᵢdᵢ vᵢ(gᵢ − vᵢ).

The last sum is nonnegative on X by Lemma 1, since pᵢdᵢ > 0. ∎

The leak rates dᵢ appear only in the term that is dropped, with a favourable
sign. This is why no relation between D and P or W is needed, unlike the
Lur'e–Postnikov argument in y = Wx + u used when DW = WD.

## Proof of the theorem

*Existence.* X is a compact convex set and x ↦ D⁻¹ clip(Wx + u) maps it
into itself, so by Brouwer it has a fixed point, which is a zero of f in X.

*Uniqueness.* Let x, x' be zeros of f and δ = x − x'. Put a = Wx + u and
b = Wx' + u. For each i, clip is nondecreasing and 1-Lipschitz on ℝ, so
(clip(aᵢ) − clip(bᵢ))² ≤ (clip(aᵢ) − clip(bᵢ))(aᵢ − bᵢ). Since
clip(aᵢ) − clip(bᵢ) = dᵢδᵢ and aᵢ − bᵢ = (Wδ)ᵢ, this reads
dᵢ²δᵢ² ≤ dᵢδᵢ(Wδ)ᵢ, so δᵢ(Aδ)ᵢ = δᵢ((Wδ)ᵢ − dᵢδᵢ) ≥ 0. Summing with
weights pᵢ gives δᵀPAδ ≥ 0, while δᵀPAδ = −δᵀMδ < 0 unless δ = 0. So
x = x'. (This part is known: Betteti et al., Prop. 4.)

*Stability.* V is continuous, V(x*) = 0, V > 0 on X \ {x*} (Lemma 2 and
uniqueness), and V is nonincreasing along solutions in X (Lemma 3). Given
ε > 0, let m = min of V over the compact set {x ∈ X : |x − x*| = ε} (if that
set is empty there is nothing to prove), so m > 0. By continuity there is
η ∈ (0, ε) with V < m on {x ∈ X : |x − x*| < η}. A solution starting there
keeps V < m, stays in X, and so never reaches distance ε from x*. Hence x*
is Lyapunov stable relative to X.

*Attraction.* Let x(t) be a solution starting in X. Its orbit stays in the
compact set X, so its ω-limit set Ω is nonempty, compact, invariant and
contained in X. V(x(t)) is nonincreasing and bounded below, so it tends to a
limit c, and V ≡ c on Ω. On a solution inside Ω, V̇ = 0, so by (1)
vᵀMv = 0, so v = 0, so every point of Ω is a zero of f, that is, Ω = {x*}.
Therefore x(t) → x*. (This is LaSalle's invariance principle.) ∎

## Remarks

1. The argument gives a little more: the rate inequality
   V̇ ≤ −λ_min(M)|v|² holds along every solution in X. Starting outside X,
   each coordinate satisfies ẋᵢ ≥ −dᵢxᵢ and ẋᵢ ≤ 1 − dᵢxᵢ, so the distance
   to X decays like e^{−dᵢt}; we do not claim convergence from outside X
   here, since the claim is about X.
2. The proof uses only that each activation is the projection onto an
   interval and that y = Dx lives in that interval. It works unchanged for
   clip to any box ∏[0, mᵢ] with X = ∏[0, mᵢ/dᵢ], and for the Dale
   (signed-column) networks of Betteti et al., which are a special case.
3. Exponential convergence is not claimed. Near an equilibrium where some
   neuron is strictly saturated, V grows only linearly in |v|, so (1) alone
   does not give an exponential rate. Retnaraj et al. prove global exponential
   stability for the fast projected limit of this family; whether the
   original network is globally exponentially stable for all D is left open.
4. For D = dI the same V works; the novelty is that it needs no commutation.
