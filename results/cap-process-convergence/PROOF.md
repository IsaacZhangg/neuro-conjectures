# Proof

Agent-drafted. Theorems A, B and C below are proved in full here, with the
three gaps found by the agent review (REVIEW.md) closed in this version; the
torus proposition (Section 6) has one numerical input, recorded by check.py.
Global convergence from every start in R^d, d ≥ 2, is not proved
(Section 7).

## 1. Setting

Fix d ≥ 1 and α > 0. A *state* is a measurable set A ⊂ R^d with |A| = α,
up to null sets. For a kernel g write F_A = g * 1_A and
E(A) = ∫_A F_A = ⟨1_A, g * 1_A⟩ (the *energy*).

The **α-cap** of A is any measurable B with |B| = α and
{F_A > C} ⊆ B ⊆ {F_A ≥ C} for a constant C = C_A (the cap threshold). This is
Definition 3.1 of Reid and Vempala, moved from [0, 1] to R^d. When the level
set {F_A = C} is null, B is unique up to a null set and we write B = T(A).
The cap process is A_{t+1} = a cap of A_t.

Kernel hypotheses, used in different combinations:

- **(R)** g(x) = φ(|x|) with φ: [0, ∞) → (0, ∞) continuous, C^1 on (0, ∞),
  φ' < 0 on (0, ∞), and g, ∇g ∈ L^1(R^d).
- **(P)** g is positive definite: its Fourier transform ĝ is ≥ 0. **(P+)**:
  ĝ > 0 almost everywhere and ĝ ∈ L^1.
- **(A)** for every f ∈ L^∞ with 0 ≤ f ≤ 1 and ∫ f < ∞, f ≠ 0, the function
  g * f is real-analytic on R^d.

The class **G** used in Theorem C is the Gaussian scale mixtures
g(x) = ∫ exp(−|x|²/(2s²)) dμ(s), μ a nonzero finite positive measure on a
compact interval [a, b] ⊂ (0, ∞); a single Gaussian is the case of a point
mass. These satisfy (R) and (P+) (ĝ is a positive mixture of Gaussians). They
satisfy (A): for z = x + iy ∈ C^d, |exp(−(z − w)²/(2s²))| ≤
exp(|y|²/(2a²)) exp(−|x − w|²/(2b²)) for w ∈ R^d and s ∈ [a, b], so
g * f(z) = ∫ g(z − w) f(w) dw converges locally uniformly on C^d and is
entire. (Real-analyticity of g alone would not be enough.)

Facts used throughout. Under (R), F_A is C^1, ∇F_A = (∇g) * 1_A, F_A > 0
everywhere and F_A(x) → 0 as |x| → ∞ (g ∈ L^1, 1_A ∈ L^1 ∩ L^∞). Hence the
cap threshold satisfies 0 < C_A ≤ sup F_A, and every cap is bounded up to a
null set. Under (A), F_A = g * 1_A is real-analytic and not constant (it is
positive and tends to 0), so all its level sets are null; then C_A is unique and T(A) is well defined.

## 2. Theorem A: the energy never decreases, so the process never cycles

**Theorem A.** Let g be integrable, bounded, even and positive definite (P).
If B is an α-cap of A, then

E(B) = E(A) + 2(∫_B F_A − ∫_A F_A) + ‖1_B − 1_A‖_g² ≥ E(A),

where ‖h‖_g² = ⟨h, g * h⟩ = ∫ ĝ |ĥ|² ≥ 0. Under (P+), E(B) = E(A) only if
|A Δ B| = 0. Hence, under (P+), every periodic orbit of the cap process (any
tie-breaking) is a fixed point, and along every orbit E(A_t) increases to a
finite limit with Σ_t ‖1_{A_{t+1}} − 1_{A_t}‖_g² < ∞.

*Proof.* The identity is the expansion of ⟨1_B, g * 1_B⟩ with
1_B = 1_A + h, using that g is even. Bathtub principle: with C = C_A,
∫_B F_A − ∫_A F_A = ∫_{B∖A} F_A − ∫_{A∖B} F_A ≥ C|B∖A| − C|A∖B| = 0,
because F_A ≥ C a.e. on B and F_A ≤ C a.e. off B, and |B∖A| = |A∖B|.
Under (P+), ‖h‖_g = 0 forces ĥ = 0 a.e., so h = 0. If A_{t+p} = A_t with
A_{t+1} ≠ A_t, then E(A_t) < E(A_{t+1}) ≤ … ≤ E(A_{t+p}) = E(A_t), a
contradiction. E is bounded by α‖g‖_1, and the telescoping sum bounds the
increments. ∎

*Lean.* The same statement for the discrete cap process on a finite set of
neurons with a symmetric positive (semi)definite weight matrix is proved in
Lean (FORMALIZATION.md). A Gaussian kernel sampled at finitely many distinct
points is such a matrix, so this covers the grid simulations of check.py.

*Remark.* For an even kernel that is not positive definite (for example a
Mexican hat), the Goles-type functional L_t = ⟨1_{A_{t+1}}, g * 1_{A_t}⟩ is
still nondecreasing, by the same bathtub step; when the caps are unique (null
level sets) this allows periodic orbits of period at most 2 only. We use positive definiteness to exclude those too.

## 3. Theorem B: every fixed point is a ball

**Theorem B.** Assume (R). Let S have |S| = α and S = {F_S ≥ C} up to a null
set for some C. (If ties at the threshold are allowed, a fixed point satisfies
this whenever {F_S = C} is null, which is automatic under (A).) Then S is, up to a
null set, a closed ball of measure α. Conversely every ball of measure α is a
fixed point.

The argument is the method of moving planes, as for nonlocal overdetermined
problems (Reichel 2009; Ciraolo, Figalli, Maggi and Novaga 2018; Bucur and
Fragalà 2022; Cygan and Grzywny 2024). We give it in full because the
self-referential condition S = {g * 1_S ≥ C} is not literally covered there.

*Proof.* Replace S by the closed set {F_S ≥ C}; this changes S by a null set
and leaves F := F_S unchanged. As noted in Section 1, C > 0 and S is
compact.

Fix a unit vector e. For λ ∈ R let H_λ = {x · e > λ}, let σ_λ be the
reflection in Π_λ = {x · e = λ}, and write x' = σ_λ x. Property P(λ):
for every x ∈ S ∩ H_λ, x' ∈ S. It holds for λ > max_S x · e and fails for
λ < min_S x · e. Let λ* = inf{λ : P(μ) holds for every μ ≥ λ}. Since S is
closed, P(λ*) holds.

*Two identities.* Fix λ and H = H_λ. Splitting R^d into H and σ(H) and using
|x − y'| = |x' − y|,

(1) F(x) − F(x') = ∫_H [g(x − y) − g(x' − y)] (1_S(y) − 1_S(y')) dy,

and for x ∈ Π_λ, since ∂_e g(x − y') = −∂_e g(x − y),

(2) ∂_e F(x) = ∫_H q_x(y) (1_S(y) − 1_S(y')) dy,
q_x(y) = ∂_e[g(x − y)] = |φ'(|x − y|)| (y · e − λ)/|x − y| > 0.

For x, y ∈ H, |x − y| < |x' − y|, so the bracket in (1) is > 0.

*Step 1: S is symmetric about Π_{λ*}.* Take λ = λ*. By P(λ*),
1_S(y) − 1_S(y') ≤ 0 on H, with equality off
D = {y ∈ H : y ∉ S, y' ∈ S}. Suppose |D| > 0. Then by (1),
F(x') > F(x) for every x ∈ H, and by (2), ∂_e F < 0 on Π_{λ*}. By the
definition of λ*, there are μ_n ↑ λ* and x_n ∈ S with x_n · e > μ_n and
σ_{μ_n} x_n ∉ S, that is F(σ_{μ_n} x_n) < C ≤ F(x_n). Pass to a subsequence
x_n → x̄ ∈ S (S is compact), x̄ · e ≥ λ*.

- If x̄ · e > λ*, continuity gives F(σ_{λ*} x̄) ≤ C ≤ F(x̄), against
  F(σ_{λ*} x̄) > F(x̄).
- If x̄ ∈ Π_{λ*}, the mean value theorem on the segment from x_n to
  σ_{μ_n} x_n (direction −e, length 2(x_n · e − μ_n) > 0) gives a point ξ_n on
  it with ∂_e F(ξ_n) > 0. Then ξ_n → x̄ and, ∇F being continuous,
  ∂_e F(x̄) ≥ 0, against ∂_e F < 0 on Π_{λ*}.

So |D| = 0, S is symmetric about Π_{λ*} up to a null set, F is exactly
symmetric, and so is S = {F ≥ C}.

*Step 2: S is a ball.* Each symmetry hyperplane passes through the barycenter
b of S. So S is invariant under the reflections in all hyperplanes through b,
which generate the orthogonal group about b: S = {b + x : |x| ∈ R} for a
closed bounded set R ⊂ [0, ∞). If R is not an interval [0, ρ], pick
r_1 ∉ R and r_2 ∈ R with r_1 < r_2, and take λ = b · e + (r_1 + r_2)/2 > λ* = b · e.
The point b + r_2 e lies in S ∩ H_λ, and its reflection b + r_1 e is not in S,
so P(λ) fails for a λ > λ*, a contradiction. So S is a closed ball, of
measure α.

*Converse.* Let B be a ball centred at 0 and |x| < |z|. Apply (1) with Π the
perpendicular bisector of x and z and H its side containing x, which contains
0. For y ∈ H, |y'| > |y|, so 1_B(y) − 1_B(y') ≥ 0, and > 0 on a set of
positive measure. Hence F_B(x) > F_B(z): F_B is strictly radially
decreasing, its superlevel sets are concentric balls, and B = {F_B ≥ C}
with C its boundary value. ∎

## 4. Theorem C: convergence of every tight orbit, and of every start near a ball

From here on g ∈ **G** (Gaussian scale mixtures with compact scale set). Then
T is defined everywhere, and:

- **E is Lipschitz in measure**: |E(A) − E(B)| ≤ 2‖g‖_1 |A Δ B|, since
  E(A) − E(B) = ⟨1_A − 1_B, g * (1_A + 1_B)⟩.
- **T is continuous in measure**: if |A_n Δ A| → 0 then F_{A_n} → F_A
  uniformly, C_{A_n} → C_A (the map c ↦ |{F_A ≥ c}| is continuous and strictly
  decreasing on (0, sup F_A), because the level sets are null and
  {c_1 < F_A < c_2} is open and nonempty), and since {F_A = C_A} is null and
  bounded, |T(A_n) Δ T(A)| → 0.
- **The step size goes to 0 uniformly**: write ĝ = |k̂|² with k ∈ L^2
  (possible since ĝ ∈ L^1). Then ‖g * h‖_∞ ≤ ‖k‖_2 ‖h‖_g, so by Theorem A,
  ‖F_{A_{t+1}} − F_{A_t}‖_∞ → 0.

Let e(m) be the energy of a ball of measure m. By Riesz's rearrangement
inequality E(A) ≤ e(|A|).

**Theorem C.** Let g ∈ G and d ≥ 1.

(i) If an orbit is tight up to translations, that is there are x_t with
sup_t |A_t ∖ B(x_t, R)| → 0 as R → ∞, then
dist(A_t, balls) := inf over balls B of measure α of |A_t Δ B| → 0.

(ii) There is ε_0 = ε_0(g, α, d) > 0 such that every orbit with
E(A_0) > e(α) − ε_0 is tight up to translations, hence converges in shape to a
ball. By the Lipschitz bound this holds whenever |A_0 Δ B| < ε_0/(2‖g‖_1) for
some ball B of measure α.

*Proof of (i).* Write Ã_t = A_t − x_t and F̃_t = F_{Ã_t}. The F̃_t are
uniformly bounded and uniformly Lipschitz (‖∇g‖_1), and tightness gives
sup_t F̃_t(x) → 0 as |x| → ∞. By Arzelà–Ascoli, along any subsequence a
further subsequence has F̃_t → F̃ uniformly, and 1_{Ã_t} → f weakly-* with
0 ≤ f ≤ 1, ∫ f = α (tightness), F̃ = g * f. F̃ > 0 everywhere and is
real-analytic, so its level sets are null. The thresholds C_t stay bounded
below along the subsequence: if C_t → 0, then
α = |{F̃_t ≥ C_t}| ≥ |{F̃ ≥ δ}| − o(1) for every δ > 0, and the right side
tends to ∞ as δ → 0. So C_t → c > 0 along a further subsequence, and the
cap of Ã_t, which is the translate A_{t+1} − x_t, converges in measure to
{F̃ ≥ c} (uniform convergence, null level set). Thus the orbit, modulo
translations, is precompact in measure. Its ω-limit set Ω, taken
modulo translations, is nonempty, invariant under T (continuity of T and
translation equivariance), and E is constant on Ω, equal to lim E(A_t). For
L ∈ Ω, E(T(L)) = E(L), so T(L) = L by Theorem A, and L is a ball by
Theorem B. Hence every limit point of the translated orbit is a ball, which is
the claim. ∎

*Proof of (ii).* Suppose E(A_t) ≥ E(A_0) =: E_0 > 0 for all t (Theorem A).

*A floor for the threshold.* For any A and R,
F_A(x) ≤ g(0) |A ∩ B(x, R)| + φ(R) α. Take R_0 = R_0(E_0) the least R ≥ 0
with α² φ(R) ≤ E_0/2 (so R_0 decreases as E_0 grows).
Since E(A_t) ≤ α sup F_{A_t}, some x has
|A_t ∩ B(x, R_0)| ≥ η_0 := E_0/(2α g(0)). Let ρ_0 be the radius of the ball
of measure 2α. On B(x, ρ_0), F_{A_t} ≥ η_0 φ(ρ_0 + R_0) =: c_0, a set of
measure 2α > α, so C_{A_t} ≥ c_0 for every t.

*Every point carries mass.* Every y ∈ A_{t+1} has F_{A_t}(y) ≥ c_0, so
F_{A_{t+1}}(y) ≥ c_0 − ‖F_{A_{t+1}} − F_{A_t}‖_∞ ≥ c_0/2 for t ≥ t_0. With
r_1 chosen so that α φ(r_1) = c_0/4, this gives
|A_t ∩ B(y, r_1)| ≥ η_2 := c_0/(4 g(0)) for every y ∈ A_t, t > t_0.

*Concentration compactness.* If the orbit is not tight up to translations,
there is a subsequence with no tight sub-subsequence (each single set is
tight). Lions' lemma (Lions 1984, Lemma I.1) gives a further subsequence with
either vanishing, sup_x |A_t ∩ B(x, R)| → 0 for every R, or dichotomy: there
is β ∈ (0, α) such that for every ε > 0 there are R = R(ε), points y_t, radii
R_t with R_t − R → ∞, and a splitting A_t = A_t^1 ∪ A_t^2 ∪ N_t with
A_t^1 ⊂ B(y_t, R), A_t^2 outside B(y_t, R_t), N_t the part in between, and,
for t large, ||A_t^1| − β| ≤ ε, ||A_t^2| − (α − β)| ≤ ε, |N_t| ≤ ε.

- Vanishing forces E(A_t) ≤ α (g(0) sup_x |A_t ∩ B(x, R)| + φ(R) α) → 0
  as t → ∞ and then R → ∞, against E(A_t) ≥ E_0.
- Under dichotomy, fix ε. For large t, R_t > R + 2r_1, so a point of A_t^1
  has its r_1-ball inside B(y_t, R + r_1) and meets only A_t^1 ∪ N_t; hence
  η_2 ≤ |A_t^1| + ε, and likewise η_2 ≤ |A_t^2| + ε. So
  β ∈ [η_2 − 2ε, α − η_2 + 2ε]. By Riesz, and since the cross term between
  A_t^1 and A_t^2 is at most α² φ(R_t − R),
  E(A_t) ≤ e(|A_t^1|) + e(|A_t^2|) + 2α² φ(R_t − R) + 4‖g‖_1 ε,
  so E_0 ≤ e(β) + e(α − β) + 4‖g‖_1 ε + (2‖g‖_1 + 2α g(0)) ε by continuity of e
  (|e(m) − e(m')| ≤ 2‖g‖_1 |m − m'|). Letting ε → 0:
  β ∈ [η_2, α − η_2] and E_0 ≤ Θ(E_0) := max_{β ∈ [η_2, α − η_2]} [e(β) + e(α − β)].
  If η_2 > α/2 this interval is empty and dichotomy is excluded outright.

Θ(E_0) < e(α): for each β, two disjoint balls of measures β and α − β have
energy strictly above e(β) + e(α − β) (the cross term is positive since g > 0)
and at most e(α) (Riesz); the maximum over the compact β-interval is
attained. With R_0 chosen as above, η_0, c_0 and η_2 increase with E_0, so the
interval shrinks and Θ is nonincreasing in E_0. Fix any E_1 ∈ (0, e(α)) and
put ε_0 = e(α) − max(E_1, Θ(E_1)) > 0 (take Θ(E_1) = −∞ for an empty
interval). If E_0 > e(α) − ε_0, then E_0 > E_1 and E_0 > Θ(E_1) ≥ Θ(E_0), so
neither vanishing nor dichotomy can occur, and the orbit is tight. Part (i)
finishes. ∎

*What (i) and (ii) do not give.* Convergence is in shape, modulo
translation: the theorem does not say the centre of A_t converges. The
linearization at a ball (Section 5) suggests it does, at an exponential rate,
and the simulations agree, but this is not proved here.

## 5. Linear stability of the ball (heuristic, not used above)

For a normal perturbation r = R + ε h(θ) of the boundary of a ball, F of the
perturbed set changes on the sphere by ε times the spherical convolution of h
with g restricted to the sphere, and the cap moves the boundary by that
change divided by |∂_r F_B(R)|. By Funk–Hecke the spherical harmonic of
degree ℓ is multiplied by λ_ℓ = μ_ℓ/μ_1, where μ_ℓ are the Funk–Hecke
coefficients of the kernel on the sphere (λ_0 is removed by the volume
constraint). For the Gaussian, μ_ℓ ∝ I_{ℓ+ν}(R²/σ²) with ν = d/2 − 1, which
is positive and strictly decreasing in ℓ. So λ_1 = 1 (translations, neutral)
and 0 < λ_ℓ < 1 for ℓ ≥ 2: the family of balls is normally attracting. The
same holds for Gaussian scale mixtures. Making this rigorous would give
convergence of the centre for starts near a ball.

## 6. The answer depends on the space: a counterexample on the torus

**Proposition.** On the torus T² = R²/Z² with the periodized Gaussian
g_σ(x) = Σ_{k ∈ Z²} exp(−|x + k|²/(2σ²)), σ = 0.05, and α = 1/2:

(a) the band S = {x : dist(x_1, Z) ≤ 1/4} is a fixed point that is not a
disk;

(b) every start with |A_0 Δ S| < δ := (E(S) − E(D))/(4‖g_σ‖_1) ≈ 0.0025,
where D is a disk of area 1/2, has |A_t Δ D'| ≥ δ for every t and every disk
D' of area 1/2. So an open set of starts never comes close to any disk.

*Proof.* (a) F_S depends only on x_1, with
F_S'(x_1) = Z [p(x_1 + 1/4) − p(x_1 − 1/4)], where p is the periodized 1D
Gaussian and Z = √(2π) σ. p is strictly decreasing in the distance to Z on
the circle (Jacobi triple product: p is a product of factors
1 + 2q^{2n−1} cos(2πx) + q^{4n−2}, each positive and decreasing on
[0, 1/2]). For x_1 ∈ (0, 1/2), the circle distance of x_1 − 1/4 to 0 is less
than that of x_1 + 1/4, so F_S' < 0 there. F_S is even, so {F_S ≥ F_S(1/4)}
is the band, of measure 1/2.

(b) The Fourier coefficients of g_σ are 2πσ² exp(−2π²σ²|k|²) > 0, so
Theorem A holds on T² with the same proof. Translations of the torus preserve
energy, so every disk of area 1/2 has energy E(D). check.py computes, by
quadrature with a stated tolerance, E(S) = 0.0072273… and
E(D) = 0.0070701… (with all periodic images), so E(S) − E(D) ≈ 1.57 × 10⁻⁴,
and ‖g_σ‖_1 = 2πσ² ≈ 0.0157. Then
E(A_t) ≥ E(A_0) ≥ E(S) − 2‖g_σ‖_1 δ, and
|A_t Δ D'| ≥ (E(A_t) − E(D))/(2‖g_σ‖_1) ≥ δ. ∎

The band wins because it has the shorter boundary (2 against √(2π) ≈ 2.51):
for small σ the energy is |A| ‖g‖_1 minus a multiple of σ times the
perimeter. The same holds for any small σ. So on a torus the single-ball
answer is false, and any convergence theorem must use the geometry of R^d.

*Bounded domains.* On the square [0, 1]² (the 2D analogue of Reid and
Vempala's [0, 1]) with α > π/4 no disk of area α fits, so convergence to a
single ball fails trivially; for smaller α the boundary still breaks
translation invariance. We do not treat bounded domains further.

## 7. What is still open

Global convergence from every start in R^d, d ≥ 2, for g ∈ G. Theorems A
to C reduce it to one scenario: an orbit that is not tight, which by the
argument of Theorem C(ii) must dichotomize, with pieces of mass at least η_2
drifting apart while the energy still increases. Each piece then behaves like
an orbit of its own, so the limit would be balls running apart. The
attraction between pieces (g > 0, decreasing) should prevent this, and in
every simulation pieces merged, but turning this into a proof needs control
of the centres, which Theorem C does not give. Kernels outside (R) behave
differently: with a Mexican-hat kernel, check.py shows a disk breaking into
nine blobs, so the radial monotonicity cannot simply be dropped.
