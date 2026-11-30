# Proof

Agent-drafted (Claude). See REVIEW.md for the review record.

## 0. Setting and notation

Deep linear network with L ≥ 2 weight matrices W_ℓ ∈ R^{n_ℓ × n_{ℓ−1}},
ℓ = 1, …, L, with n_0 = d_x and n_L = d_y. θ = (W_1, …, W_L). For b ≥ a write
W_{b:a} = W_b W_{b−1} ⋯ W_a, and P = W_{L:1}.

Data: X ∈ R^{d_x × N}, Y ∈ R^{d_y × N}, with

Σxx = XXᵀ/N, Σxy = XYᵀ/N (d_x × d_y), Σyx = Σxyᵀ, Σyy = YYᵀ/N.

Residuals R = Y − PX and M = RRᵀ/N = Σyy − PΣxy − ΣyxPᵀ + PΣxxPᵀ ⪰ 0.

The equilibrated energy (Innocenti, Achour, Singh & Buckley 2024, Theorem 1,
Eq. 5) is

F*(θ) = ½ tr(S⁻¹ M),  S = I_{d_y} + Σ_{ℓ=2}^{L} W_{L:ℓ} W_{L:ℓ}ᵀ.

S ⪰ I, so F* is a rational function of the entries of θ with nonvanishing
denominator, hence smooth (real analytic) on all of parameter space, and
F* ≥ 0.

Two more matrices recur. For L ≥ 3,

Γ = W_{L−1:1} ∈ R^{n_{L−1} × d_x},  A = I_{n_{L−1}} + Σ_{ℓ=2}^{L−1} W_{L−1:ℓ} W_{L−1:ℓ}ᵀ,

and for L = 2, Γ = W_1 and A = I_{n_1}. In both cases A ⪰ I, A does not
depend on W_1 or W_L, and

P = W_L Γ,  S = I + W_L A W_Lᵀ,  (0.1)

because W_{L:ℓ} = W_L W_{L−1:ℓ} for 2 ≤ ℓ ≤ L − 1 and W_{L:L} = W_L. Write
B = Γ Σxx Γᵀ ⪰ 0 and U = range(W_L) ⊆ R^{d_y}.

**Definitions.** A critical point is a θ with ∇F*(θ) = 0. We call a critical
point that is neither a local minimum nor a local maximum a saddle. It is
strict if the Hessian ∇²F*(θ) has a negative eigenvalue, and non-strict
otherwise (Hessian positive semidefinite). The source's Definition 1 is
slightly different: it calls any critical point with a negative Hessian
eigenvalue a strict saddle (this includes local maxima), and a critical point
with a positive semidefinite Hessian and an escape direction at higher order a
non-strict saddle. The counterexamples below are non-strict saddles under both
readings, and the positive results (negative eigenvalue at every critical
point that is not a global minimum) are strict under both.

**Fact 0.1** (residual floor). Let Π_X = Xᵀ(XXᵀ)⁺X, the orthogonal projection
onto the row space of X, and Σ_res = Y(I − Π_X)Yᵀ/N = Σyy − Σyx Σxx⁺ Σxy.
Then M ⪰ Σ_res for every θ.

*Proof.* Y − PX = Y(I − Π_X) + (YΠ_X − PX), and the cross term vanishes:
Y(I − Π_X)(Π_X Yᵀ − Xᵀ Pᵀ) = 0 because (I − Π_X)Π_X = 0 and (I − Π_X)Xᵀ = 0.
So NM = Y(I − Π_X)Yᵀ + (YΠ_X − PX)(YΠ_X − PX)ᵀ ⪰ Y(I − Π_X)Yᵀ. Finally
Y Xᵀ (XXᵀ)⁺ X Yᵀ = N Σyx (NΣxx)⁺ N Σxy = N Σyx Σxx⁺ Σxy. ∎

**Fact 0.2** (block structure of S). By (0.1), S − I = W_L A W_Lᵀ has range in
U and is symmetric. So S is the identity on U^⊥ and maps U into U. The same
holds for S⁻¹, and S⁻¹ maps U onto U.

**Fact 0.3** (expansion in W_L). Fix W_1, …, W_{L−1} and put W_L = E. Then,
uniformly for W_1, …, W_{L−1} in a bounded set,

F* = ½ tr Σyy − tr(EΓΣxy) + ½ tr(EBEᵀ) − ½ tr(EAEᵀΣyy) + O(|E|³).  (0.2)

*Proof.* By (0.1), M = Σyy − EΓΣxy − ΣyxΓᵀEᵀ + EBEᵀ and
S⁻¹ = (I + EAEᵀ)⁻¹ = I − EAEᵀ + O(|E|⁴). Multiply, keep terms of order at most
two in E, and use tr(ΣyxΓᵀEᵀ) = tr(EΓΣxy). ∎

**Fact 0.4** (critical points with W_L = 0, any data). A point with W_L = 0
is critical if and only if ΓΣxy = 0. Every such point has F* = ½ tr Σyy, and
the Hessian quadratic form there is, for a direction v = (D_1, …, D_{L−1}, E),

q(v) = −2 tr(E Γ′[D] Σxy) + tr(EBEᵀ) − tr(EAEᵀΣyy),  (0.3)

where Γ′[D] = d/ds Γ(W_1 + sD_1, …, W_{L−1} + sD_{L−1}) at s = 0, and A, B are
evaluated at the point.

*Proof.* On the set {W_L = 0}, F* = ½ tr Σyy is constant, so all partial
derivatives with respect to W_1, …, W_{L−1} vanish there. By (0.2) the gradient
with respect to W_L at E = 0 is −(ΓΣxy)ᵀ. This gives the first two claims.
For the Hessian, put θ(s) = θ + sv. Then Γ(s) = Γ + sΓ′[D] + O(s²), and A, B
change by O(s). By (0.2) with E replaced by sE,

F*(θ(s)) = ½ tr Σyy − s tr(EΓΣxy) − s² tr(EΓ′[D]Σxy)
          + (s²/2)[tr(EBEᵀ) − tr(EAEᵀΣyy)] + O(s³).

The O(s) term vanishes because ΓΣxy = 0. Twice the s² coefficient is (0.3). ∎

## 1. Lemma 1 (every critical point, any data)

**Lemma 1.** At every critical point θ:

1. M S⁻¹ W_L = 0;
2. range(M) ⊆ U^⊥, equivalently M u = 0 for every u ∈ U;
3. S⁻¹M = M S⁻¹ = M, so F*(θ) = ½ tr M;
4. PX = Π_U Y, where Π_U is the orthogonal projection onto U.

*Proof.* Consider the curve θ_t that replaces W_L by e^t W_L and W_{L−1} by
e^{−t} W_{L−1}. The product W_L W_{L−1} is unchanged, so P and every W_{L:ℓ}
with ℓ ≤ L − 1 are unchanged; only W_{L:L}W_{L:L}ᵀ = W_L W_Lᵀ becomes
e^{2t} W_L W_Lᵀ. Hence M is constant along the curve and
dS/dt|_{t=0} = 2 W_L W_Lᵀ. Since θ is critical,

0 = d/dt F*(θ_t)|_{t=0} = −½ tr(S⁻¹ (2W_LW_Lᵀ) S⁻¹ M) = −‖M^{1/2} S⁻¹ W_L‖_F².

So M^{1/2} S⁻¹ W_L = 0 and M S⁻¹ W_L = 0, which is (1). By Fact 0.2,
range(S⁻¹W_L) = S⁻¹U = U, so (1) says M vanishes on U. M is symmetric, so
range(M) ⊆ U^⊥: (2). By Fact 0.2, S⁻¹ is the identity on U^⊥ ⊇ range(M), so
S⁻¹M = M, and transposing, M S⁻¹ = M: (3). Finally range(R) = range(M) ⊆ U^⊥,
so Π_U R = 0, that is Π_U Y = Π_U P X = PX, since range(P) ⊆ U: (4). ∎

## 2. Theorem 2 (generic data: only strict saddles, and no minima)

**Theorem 2.** Assume Σ_res ≻ 0. Then:

(a) The critical points of F* are exactly the points with W_L = 0 and
W_{L−1:1} Σxy = 0. At each of them F* = ½ tr Σyy.

(b) If Σxy ≠ 0, the Hessian has a negative eigenvalue at every critical point.
So every saddle is strict, and F* has no local minimum.

(c) F* > 0 everywhere. If n_{L−1} ≥ d_y, then inf F* = 0, so the infimum is
not attained.

*Proof.* (a) At a critical point M ⪰ Σ_res ≻ 0 (Fact 0.1), so M is invertible
and Lemma 1(1) gives S⁻¹W_L = 0, hence W_L = 0. Fact 0.4 gives the rest, and
also the converse.

(b) Let θ be critical, so W_L = 0 and ΓΣxy = 0. We exhibit v with q(v) < 0
in (0.3). Write K = W_{L−1:2} ∈ R^{n_{L−1} × n_1} if L ≥ 3 and K = I_{n_1} if
L = 2, so Γ = K W_1.

*Case 1: K ≠ 0.* Take D_2 = ⋯ = D_{L−1} = 0 and D_1 = τ c aᵀ, E = b dᵀ, with
a ∈ R^{d_x}, b ∈ R^{d_y} such that aᵀΣxy b ≠ 0 (possible since Σxy ≠ 0) and
c ∈ R^{n_1}, d ∈ R^{n_{L−1}} such that dᵀKc ≠ 0 (possible since K ≠ 0). Then
Γ′[D] = K D_1 and

q(v) = −2τ (dᵀKc)(aᵀΣxy b) + tr(EBEᵀ) − tr(EAEᵀΣyy).

The last two terms do not depend on τ, so q(v) < 0 for τ of the right sign and
|τ| large.

*Case 2: K = 0* (only possible for L ≥ 3). Then Γ = 0 and B = 0. Take D = 0 and
any E ≠ 0. Then q(v) = −tr(Σyy^{1/2} EAEᵀ Σyy^{1/2}). Here Σyy ⪰ Σ_res ≻ 0 and
EAEᵀ ⪰ EEᵀ ≠ 0, so q(v) < 0.

In both cases the Hessian has a negative eigenvalue, so θ is not a local
minimum, and θ is a strict saddle unless it is a local maximum. Whether some
of these points are local maxima does not matter for the conjecture: a local
maximum is not a saddle, and every critical point that is a saddle has a
negative Hessian eigenvalue.

(c) F* = ½ tr(S⁻¹ M) with S⁻¹ ≻ 0 and M ⪰ Σ_res ≻ 0, so F* > 0. If
n_{L−1} ≥ d_y, choose G ∈ R^{d_y × n_{L−1}} with GGᵀ = I, any H ∈ R^{n_{L−1} ×
n_{L−2}} and any W_1, …, W_{L−2}; for c > 0 put W_L = cG and W_{L−1} = c⁻¹H.
Then P, and hence M, do not depend on c, while S ⪰ I + W_LW_Lᵀ = (1 + c²)I.
So F* ≤ tr M / (2(1 + c²)) → 0 as c → ∞. ∎

*Remark.* Σ_res ≻ 0 holds for data in general position whenever
N ≥ d_x + d_y, so Theorem 2 covers typical noisy regression data. It says more
than the conjecture asks: for such data the equilibrated energy has no local
minima at all, and when the last hidden layer is at least as wide as the
output its infimum 0 is approached only along weight paths that leave every
bounded set, since F* has no minimiser. For L = 2 the proof's path has
‖W_L‖ → ∞; for L ≥ 3 other paths work too, some with ‖W_L‖ bounded.

*Remark (a claim in the source).* Innocenti et al., Appendix A.3.3, state that
W_L = 0 is a necessary condition for the gradient of F* to vanish. That is not
true for all data: with realizable data there are critical points with
W_L ≠ 0, including the global minima the source itself describes in A.3.7.
Lemma 1 and Theorem 2(a) give the correct version: W_L = 0 at every critical
point when Σ_res ≻ 0.

## 3. Theorem 3 (an explicit non-strict saddle)

**Theorem 3.** Take L = 2, d_x = n_1 = d_y = 1, N = 2, x = (1, −1),
y = (1, 1). Then

F*(w_1, w_2) = (1 + w_1² w_2²) / (2(1 + w_2²)),

and θ* = (w_1, w_2) = (1, 0) is a non-strict saddle: ∇F*(θ*) = 0,
∇²F*(θ*) = 0, and every neighbourhood of θ* contains points with F* < ½ and
points with F* > ½ = F*(θ*).

*Proof.* Here Σxx = Σyy = 1, Σxy = (1·1 + (−1)·1)/2 = 0, P = w_2 w_1 and
S = 1 + w_2². So M = 1 + w_1²w_2², which gives the formula. Then

F* − ½ = w_2² (w_1² − 1) / (2(1 + w_2²)).

Write w_1 = 1 + t, w_2 = s. Then F* − ½ = s²(2t + t²)/(2(1 + s²)), whose
Taylor expansion at (0, 0) starts with the cubic term t s². So the gradient
and the Hessian at θ* are both zero. For s ≠ 0, F* − ½ < 0 when
−2 < t < 0 and F* − ½ > 0 when t > 0. ∎

The same value is obtained from the predictive coding energy itself, without
the closed form: with one hidden activity z_i per sample,

min_z ½[(z − w_1 x)² + (y − w_2 z)²] = (y − w_2 w_1 x)² / (2(1 + w_2²)),

and averaging over the two samples gives F*. The third derivative is
∂³F*/∂w_1∂w_2² (θ*) = 2. check.py verifies all of this with automatic
differentiation.

*Remark.* On the line w_2 = 0 every point is critical with F* = ½. The points
with |w_1| < 1 are local maxima (F* − ½ ≤ 0 nearby) with a negative Hessian
eigenvalue, the points with |w_1| = 1 are non-strict saddles, and the points
with |w_1| > 1 are non-strict local minima that are not global (F* − ½ ≥ 0
nearby, while inf F* = 0, approached as w_1 → 0, w_2 → ∞). So this example
also has spurious local minima.

*Remark (relation to the squared-error loss).* With Σxy = 0 the squared-error
loss ½ tr(Σyy − 2PΣxy + PΣxxPᵀ) = ½ tr Σyy + ½ tr(PΣxxPᵀ) is minimised by
P = 0. So θ* is a global minimiser of the loss, and the non-strict saddle is
created by the equilibration rather than inherited from a saddle of the loss.
The source's motivating picture, that saddles of the loss become strict in F*,
is about different points. The data here satisfy the source's standing
assumption Σyy ≻ 0 (its Section 3.2).

## 4. Theorem 4 (non-strict saddles for every depth)

**Theorem 4.** Assume Σxy = 0 (that is, XYᵀ = 0) and Σyy ≠ 0, and let
r = rank X = rank Σxx. If

n_{L−1} ≤ min(r, n_1, …, n_{L−2})  (for L = 2 this reads n_1 ≤ r),

then F* has a non-strict saddle.

*Proof.* Let m = n_{L−1}. For 2 ≤ ℓ ≤ L − 1 let W_ℓ be the n_ℓ × n_{ℓ−1}
matrix with I_m in its top-left block and zeros elsewhere (allowed since m ≤
n_ℓ and m ≤ n_{ℓ−1}). Then K := W_{L−1:2} = [I_m 0] ∈ R^{m × n_1} (K = I_m if
L = 2), which has full row rank, and A is fixed and positive definite (it
depends only on W_2, …, W_{L−1}). Let λ = λ_max(Σyy) > 0. Choose
V ∈ R^{m × d_x} with VVᵀ = I_m whose rows lie in range(Σxx) (possible since
m ≤ r), let Σxx^{+1/2} be the square root of the pseudo-inverse, and put

Γ_0 = (λA)^{1/2} V Σxx^{+1/2},  W_1 = Kᵀ(KKᵀ)⁻¹ Γ_0,  W_L = 0.

Then Γ = K W_1 = Γ_0, and since Σxx^{+1/2} Σxx Σxx^{+1/2} is the orthogonal
projection onto range(Σxx), which fixes the rows of V,
B = Γ Σxx Γᵀ = (λA)^{1/2} VVᵀ (λA)^{1/2} = λA. Call this point θ_0.

*Critical:* W_L = 0 and ΓΣxy = 0 because Σxy = 0, so θ_0 is critical by
Fact 0.4, with F*(θ_0) = ½ tr Σyy.

*Hessian PSD:* by (0.3), with Σxy = 0 and B = λA,

q(v) = λ tr(EAEᵀ) − tr(EAEᵀΣyy) = tr(A^{1/2} Eᵀ (λI − Σyy) E A^{1/2}) ≥ 0

for every direction v, since λI − Σyy ⪰ 0.

*Neither local minimum nor local maximum:* let u be a unit vector with
Σyy u = λ u, h ∈ R^m nonzero, a = hᵀAh > 0. Move to W_1 → (1 − σ)W_1 (so
Γ → (1 − σ)Γ, B → (1 − σ)²λA, A unchanged) and W_L = t u hᵀ. With Σxy = 0,
M = Σyy + t² (hᵀBh) uuᵀ and S = I + t² a uuᵀ, and an exact computation gives

F* − ½ tr Σyy = t² (hᵀBh − aλ) / (2(1 + t²a)) = t² a λ ((1 − σ)² − 1) / (2(1 + t²a)).

For t ≠ 0 this is negative when 0 < σ < 2 and positive when σ < 0. Taking σ
and t small gives points below and above F*(θ_0) in every neighbourhood. ∎

(The exact computation: S⁻¹ = I − (t²a/(1 + t²a)) uuᵀ, so
tr(S⁻¹M) = tr Σyy + t²b − (t²a/(1 + t²a))(λ + t²b) with b = hᵀBh, which
simplifies to tr Σyy + t²(b − aλ)/(1 + t²a).)

Theorem 3 is the case L = 2, d_x = n_1 = d_y = 1 (then A = 1, λ = 1, Γ = 1).

## 5. Proposition 5 (a curvature formula at every critical point)

**Proposition 5.** Let θ be a critical point with M ≠ 0, μ = λ_max(M) > 0 and
u a unit vector with Mu = μu. For h ∈ R^{n_{L−1}} let
φ(δ) = F*(θ with W_L replaced by W_L + δ u hᵀ). Then φ′(0) = 0 and

φ″(0) = hᵀ Γ Σxx Γᵀ h − μ hᵀ (A⁻¹ + W_LᵀW_L)⁻¹ h.

In particular, if rank(ΓX) < n_{L−1}, then the Hessian at θ has a negative
eigenvalue.

*Proof.* By Lemma 1(2), u = Mu/μ ∈ U^⊥. Along the curve,
P(δ) = P + δ u hᵀΓ, so

M(δ) = M + δ M_1 + δ² M_2,  M_1 = −(u gᵀ + g uᵀ),  M_2 = c uuᵀ,

with g = R Xᵀ Γᵀ h / N and c = hᵀ Γ Σxx Γᵀ h. Since g ∈ range(R) = range(M),
g ∈ U^⊥. By (0.1),

S(δ) = S + δ S_1 + δ² S_2,  S_1 = u wᵀ + w uᵀ,  S_2 = α uuᵀ,

with w = W_L A h ∈ U and α = hᵀAh. Expanding S(δ)⁻¹ to second order, the δ²
coefficient of tr(S(δ)⁻¹M(δ)) is

T = tr(S⁻¹M_2) − tr(S⁻¹S_1S⁻¹M_1) + tr(S⁻¹S_1S⁻¹S_1S⁻¹M) − tr(S⁻¹S_2S⁻¹M).

Use: S⁻¹ fixes u and g (Fact 0.2), S⁻¹MS⁻¹ = M (Lemma 1(3)), Mw = 0
(Lemma 1(2)), and uᵀw = gᵀw = 0.

- tr(S⁻¹M_2) = c uᵀS⁻¹u = c.
- tr(S⁻¹S_1S⁻¹M_1) = tr(S_1 M_1), since S⁻¹M_1S⁻¹ = M_1. Each of the four
  products in tr((uwᵀ + wuᵀ)(ugᵀ + guᵀ)) contains wᵀu or wᵀg, so this is 0.
- tr(S⁻¹S_1S⁻¹S_1S⁻¹M) = tr(S_1S⁻¹S_1M). Here S_1M = μ w uᵀ, and
  S_1S⁻¹w = u (wᵀS⁻¹w) + w (uᵀw) = (wᵀS⁻¹w) u, so the trace is μ wᵀS⁻¹w.
- tr(S⁻¹S_2S⁻¹M) = α uᵀMu = αμ.

So φ″(0) = 2 · ½ · T = c − μ(α − wᵀS⁻¹w), and by the Woodbury identity

α − wᵀS⁻¹w = hᵀ(A − AW_Lᵀ(I + W_LAW_Lᵀ)⁻¹W_LA)h = hᵀ(A⁻¹ + W_LᵀW_L)⁻¹h.

φ′(0) = 0 because θ is critical. If rank(ΓX) < n_{L−1}, pick h ≠ 0 with
hᵀΓX = 0; then c = 0 and φ″(0) = −μ hᵀ(A⁻¹ + W_LᵀW_L)⁻¹h < 0. ∎

## 6. Corollary 6 (wide last hidden layer: true for all data)

**Corollary 6.** If n_{L−1} > min(rank X, n_1, …, n_{L−2}) (for L = 2:
n_1 > rank X; in particular whenever n_{L−1} > min(d_x, n_1, …, n_{L−2})),
then for every data set (X, Y), every critical point of F* is either a global
minimum with F* = 0 or has a Hessian with a negative eigenvalue. In particular
every saddle is strict, and the conjecture holds for these architectures.

*Proof.* Γ = W_{L−1}⋯W_1 factors through spaces of dimension n_1, …,
n_{L−2}, so rank(ΓX) ≤ min(rank X, n_1, …, n_{L−2}) < n_{L−1}. At a
critical point with M ≠ 0, Proposition 5 gives a negative eigenvalue. At a
critical point with M = 0, F* = 0 = min F*. ∎

## 7. What this settles

- The conjecture as stated ("all the saddles of the equilibrated energy are
  strict") is false: Theorems 3 and 4.
- For data with XYᵀ = 0 and Σyy ≠ 0, Theorem 4 and Corollary 6 give an
  architectural dichotomy: a non-strict saddle exists if and only if
  n_{L−1} ≤ min(rank X, n_1, …, n_{L−2}).
- For data with Σ_res ≻ 0 and Σxy ≠ 0 (generic noisy data) the conjecture is
  true for every architecture (Theorem 2), and there are no local minima.
- For architectures with a wide last hidden layer the conjecture is true for
  every data set (Corollary 6).
- Not settled: data with Σxy ≠ 0 and singular Σ_res (for example exactly
  realizable data Y = TX with N ≥ d_x) when n_{L−1} ≤ min(rank X, n_1, …,
  n_{L−2}). Random searches in check.py found only strict saddles there.
- Nonlinear networks are not treated.
