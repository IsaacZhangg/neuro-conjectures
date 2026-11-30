# Proofs

Natural logarithms throughout. α, λ > 0 and −1 < u < 1 are fixed, N → ∞,
P = ⌊e^{αN}⌋, and the patterns ξ¹, …, ξ^P are independent and uniform on the
sphere S = {x ∈ ℝᴺ : |x| = √N}. The update is

T(x) = Σ_μ w_μ(x) ξ^μ,  w_μ(x) = e^{λ⟨x,ξ^μ⟩} / Σ_ν e^{λ⟨x,ξ^ν⟩},

and x₀ = uξ¹ + √(1 − u²) v with v uniform on S ∩ (ξ¹)⊥, independent of
ξ², …, ξ^P. Write x_t = Tᵗ(x₀). Put

- b = √(1 − e^{−2α}) and h(s) = α + ½ log(1 − s²), so h > 0 on (−b, b) and
  h(±b) = 0;
- for κ ∈ ℝ, g(κ) = max_{|s|≤b} {κs + h(s)} (an even function), and for λ' > 0,
  φ(λ') = g(λ')/λ' = max_{|s|≤b} {s + h(s)/λ'}; φ = φ(λ);
- λ_c = b e^{2α} = b/(1 − b²) (the condensation point, see Lemma 1).

"Whp" means with probability tending to 1 as N → ∞. Since T(x) is a convex
combination of points of S, |T(x)| ≤ √N, so |x_t| ≤ √N for t ≥ 1, and
|T(x) − ξ¹| ≤ 2√N (1 − w₁(x)).

## 0. Facts about φ and g

**Lemma 1.** (a) For λ' < λ_c the maximum in φ(λ') is attained only at
s*(λ') = (−1 + √(1 + 4λ'²))/(2λ'), which lies in (0, b) and solves
λ'(1 − s²) = s; for λ' ≥ λ_c it is attained only at s = b and φ(λ') = b.
(b) φ is continuous and nonincreasing, and φ(λ') > b for λ' < λ_c.
(c) g is convex and C¹ on (−λ_c, λ_c) with g'(κ) = s*(κ) (odd extension,
s*(0) = 0), g(0) = α and g(κ) > |κ| b there.

*Proof.* d/ds [s + h(s)/λ'] = 1 − s/(λ'(1 − s²)) is decreasing in s on
(−1, 1) and vanishes at s*(λ'). So the maximizer over [−b, b] is
min(s*(λ'), b), and s*(λ') < b iff λ' < b/(1 − b²) = λ_c. Since h ≥ 0 on
[−b, b], s + h(s)/λ' is nonincreasing in λ' for each such s, hence so is
φ. Continuity follows from Berge's maximum theorem. For λ' < λ_c the
maximizer s*(λ') is unique and differs from b, and the value at s = b is
b + h(b)/λ' = b, so φ(λ') > b. For (c), g is a maximum of affine functions of κ, hence
convex; the maximizer is unique for |κ| < λ_c, so by the envelope theorem g
is differentiable with g'(κ) = maximizer = s*(κ), which is continuous.
g(κ) − |κ|b > 0: at κ = 0 it is α, and for 0 < |κ| < λ_c it is
|κ|(φ(|κ|) − b) > 0. ∎

## 1. Overlap statistics and the free energy of the other patterns

For a fixed y ∈ S, the overlap ⟨y, ξ⟩/N of a uniform ξ ∈ S has density
proportional to (1 − s²)^{(N−3)/2} on [−1, 1], so for 0 ≤ s₁ < s₂ ≤ 1,

(1/N) log Pr[s₁ ≤ ⟨y,ξ⟩/N ≤ s₂] → ½ log(1 − s₁²),       (1.1)

and the same with s₁ and s₂ in [−1, 0] by symmetry, the exponent being that
of the endpoint closest to 0.

Fix a point y ∈ S that is independent of a family of M = e^{αN + o(N)}
patterns η¹, …, η^M (i.i.d. uniform on S), and put c_μ = ⟨y, η^μ⟩/N and
Z(κ) = Σ_μ e^{κNc_μ}.

**Lemma 2.** Fix R with 0 < R < λ_c and δ > 0. Whp, simultaneously:
(a) max_μ |c_μ| ≤ b + δ;
(b) |N⁻¹ log Z(κ) − g(κ)| ≤ δ for all |κ| ≤ R;
(c) for all |κ| ≤ R − √δ, the Gibbs mean ⟨c⟩_κ = Σ c_μ e^{κNc_μ}/Z(κ)
    satisfies |⟨c⟩_κ − s*(κ)| ≤ ω(δ), where ω(δ) → 0 as δ → 0 depends only
    on α and R;
(d) max_μ e^{κNc_μ}/Z(κ) ≤ e^{−c₀N} for all |κ| ≤ R, where
    c₀ = ½ min_{|κ|≤R} (g(κ) − |κ|b) > 0, provided δ is small enough
    (δ(1 + R) < c₀/2 suffices).

*Proof.* (a) By (1.1) and a union bound, Pr[some |c_μ| > b + δ] ≤
2M e^{N(½ log(1 − (b+δ)²) + o(1))} = e^{N(α + ½log(1−(b+δ)²)) + o(N)} → 0,
because α + ½log(1 − b²) = 0.

(b) Upper bound. On the event of (a), Z(κ) = Z̃(κ) := Σ_μ e^{κNc_μ}
𝟙{|c_μ| ≤ b + δ'}, and by (1.1) and Laplace's method
E Z̃(κ) = e^{N max_{|s|≤b+δ'} (κs + α + ½log(1−s²)) + o(N)}. The maximum
tends to g(κ) as δ' → 0, uniformly in |κ| ≤ R. By Markov's inequality, for
each fixed κ, Z̃(κ) ≤ e^{N(g(κ) + δ/2)} with probability ≥ 1 − e^{−δN/5}
once δ' is small. Lower bound: for fixed κ, take s = s*(κ) ∈ (−b, b); the
number of μ with c_μ ∈ [s − δ'', s + δ''] is binomial with mean
e^{N(h(s) + o(1))}, and h(s) > 0, so by Chebyshev it is at least half its
mean whp; this gives Z(κ) ≥ e^{N(g(κ) − δ/2)}. Both bounds hold at the
finitely many points of a grid of mesh δ/4 in [−R, R], and N⁻¹ log Z and
g are both 1-Lipschitz in κ (the derivative of
N⁻¹ log Z is ⟨c⟩_κ ∈ [−1, 1], that of g is s* ∈ [−1, 1]), so (b) holds
uniformly.

(c) f_N(κ) = N⁻¹ log Z(κ) is convex with f_N' = ⟨c⟩_κ. On the event of (b),
for 0 < ε ≤ √δ and |κ| ≤ R − √δ (so that κ ± ε stays in [−R, R]),
⟨c⟩_κ ≤ (f_N(κ + ε) − f_N(κ))/ε ≤ (g(κ + ε) − g(κ) + 2δ)/ε ≤ s*(κ) +
m(ε) + 2δ/ε, where m is the modulus of continuity of s* on [−R, R]; the
lower bound is symmetric. Take ε = √δ (for δ < 1): ω(δ) = m(√δ) + 2√δ.

(d) On (a) and (b), max_μ e^{κNc_μ}/Z(κ) ≤ e^{|κ|N(b+δ)}/e^{N(g(κ)−δ)} =
e^{−N(g(κ) − |κ|b − δ(1 + |κ|))} ≤ e^{−c₀N}, using Lemma 1(c) and the
compactness of [−R, R]. ∎

## 2. The success side: u > φ

**Theorem A.** Suppose φ < 1 and φ < u < 1. There is c > 0 such that whp
|x_t − ξ¹| ≤ 2√N e^{−cN} for every t ≥ 1. In particular D_N → 0 in
probability, and Pr[D_N < η] → 1 for every η > 0.

This needs no condition on λ beyond φ < 1; it covers the condensed regime.

*Proof.* Fix δ, ε > 0 with δ < (u − φ)/2 and 1 − φ − δ − 2ε > 0. Let
Z₁(x) = Σ_{μ≥2} e^{λ⟨x,ξ^μ⟩}.

Both x₀ and ξ¹ lie in S and are independent of ξ², …, ξ^P. For y ∈ S
independent of these P − 1 patterns, on the event of Lemma 2(a) (with
δ' ↓ 0) the first-moment bound of Lemma 2(b) applies to κ = λ for every
λ > 0, condensed or not, because it only uses the truncation:
E[Z₁(y) 𝟙{all |c_μ| ≤ b + δ'}] = e^{N max_{|s|≤b+δ'}(λs + h(s)) + o(N)} and
the maximum tends to λφ. By Markov, whp

Z₁(x₀) ≤ e^{λN(φ+δ)} and Z₁(ξ¹) ≤ e^{λN(φ+δ)}.        (2.1)

*Step 1.* ⟨x₀, ξ¹⟩ = Nu, so 1 − w₁(x₀) ≤ Z₁(x₀) e^{−λNu} ≤
e^{−λN(u−φ−δ)} and |x₁ − ξ¹| ≤ 2√N e^{−λN(u−φ)/2}.

*Invariance of a ball.* Let B = {x : |x − ξ¹| ≤ ε√N}. For x ∈ B and μ ≥ 2,
⟨x, ξ^μ⟩ ≤ ⟨ξ¹, ξ^μ⟩ + εN and ⟨x, ξ¹⟩ ≥ N − εN, so
1 − w₁(x) ≤ Z₁(x) e^{−λ⟨x,ξ¹⟩} ≤ e^{2λεN} Z₁(ξ¹) e^{−λN} ≤
e^{−λN(1−φ−δ−2ε)}. Hence T(B) ⊆ {|x − ξ¹| ≤ 2√N e^{−cN}} ⊆ B with
c = λ(1 − φ − δ − 2ε) for N large. Since x₁ ∈ B, induction gives
|x_t − ξ¹| ≤ 2√N e^{−min(c, λ(u−φ)/2)N} for all t ≥ 1. ∎

## 3. The failure side: u < φ

### 3.1 The energy

Let F(x) = log Σ_μ e^{λ⟨x,ξ^μ⟩} and E(x) = ½|x|² − F(x)/λ. Then T = ∇F/λ.

**Lemma 3 (descent).** E(T(x)) ≤ E(x) − ½|T(x) − x|² for every x.

*Proof.* F/λ is convex, so F(y)/λ ≥ F(x)/λ + ⟨T(x), y − x⟩. With y = T(x):
E(T(x)) ≤ ½|T|² − F(x)/λ − ⟨T, T − x⟩ = ½|x|² − F(x)/λ − ½|T − x|². ∎

This is the concave-convex procedure reading of the update, as in Ramsauer
et al. (2020); we include the two-line proof.

**Lemma 4 (the pattern sits at energy −N/2).** Fix η, δ > 0 with
1 − φ ≥ δ + 2η. On the event Z₁(ξ¹) ≤ e^{λN(φ+δ)} of (2.1),
E(x) ≥ −N/2 − (log 2)/λ for every x with |x − ξ¹| ≤ η√N.

*Proof.* log(a + b) ≤ log 2 + max(log a, log b). First,
½|x|² − ⟨x, ξ¹⟩ = ½|x − ξ¹|² − N/2 ≥ −N/2. Second, as in the proof of
Theorem A, log Z₁(x) ≤ log Z₁(ξ¹) + ληN ≤ λN(φ + δ + η), and
|x| ≥ (1 − η)√N, so ½|x|² − log Z₁(x)/λ ≥ N(½(1 − η)² − φ − δ − η) ≥ −N/2
because ½(1 − η)² + ½ = 1 − η + η²/2 ≥ 1 − η ≥ φ + δ + η, the last step
being the hypothesis 1 − φ ≥ δ + 2η. Combine:
E(x) ≥ min of the two lower bounds − (log 2)/λ. ∎

So if E(x_{t₀}) < −N/2 − (log 2)/λ at some time t₀, Lemma 3 keeps every
later iterate out of the ball of radius η√N around ξ¹, and D_N ≥ η.

### 3.2 The first steps follow a ray

Decompose every pattern along x₀: ξ^μ = c_μ x₀ + ζ^μ with c_μ = ⟨x₀, ξ^μ⟩/N
and ζ^μ ⊥ x₀. Then c₁ = u. For μ ≥ 2, conditionally on x₀ and on all the
c_ν, the vectors ζ^μ are independent, ζ^μ is uniform on the sphere of radius
√(N(1 − c_μ²)) in x₀⊥, and in particular E[ζ^μ | c] = 0. (The pattern
distribution is invariant under rotations fixing x₀, and x₀ is independent
of ξ², …, ξ^P.)

Define the ray map ψ(r) = s*(λr) and r₀ = 1, r_{t+1} = ψ(r_t). If λ ≤ 1 then
ψ(r) < λr ≤ r for r > 0 and r_t ↓ 0. If λ > 1, the positive fixed point of ψ
solves λ(1 − r²) = 1, that is r* = √(1 − 1/λ), ψ is increasing, ψ(r) < r for
r > r*, and r_t ↓ r*. Write r_∞ for the limit and put

e_ray(r) = ½r² − g(λr)/λ,  e_∞ = e_ray(r_∞).

At r = 0, e_∞ = −α/λ. At r = r* (λ > 1), s*(λr*) = r*, so
g(λr*) = λr*² + h(r*) = λ − 1 + α − ½ log λ and
e_∞ = −½ + (1 − 2α + log λ)/(2λ).

**Proposition 5.** Suppose λ < λ_c and u < φ. For every fixed t ≥ 0 we can
write x_t = m_t x₀ + e_t where, in probability, m_t → r_t,
|e_t|/√N → 0 (indeed |e_t| ≤ √N e^{−aN} whp for some a = a(t) > 0), and
E(x_t)/N → e_ray(r_t).

*Proof.* Put R = (λ + λ_c)/2 and fix δ with √δ < (λ_c − λ)/2, to be taken small
below. Apply Lemma 2 to y = x₀ and the P − 1 patterns ξ², …, ξ^P. Write
Z(κ) = Σ_{μ≥2} e^{κNc_μ}, and for r in I = [−σ, 1] with σ = min(1, α/(2λ)),
p_μ(r) = e^{λrNc_μ}/Z(λr) (μ ≥ 2). Every κ = λr with r ∈ I has
|κ| ≤ λ ≤ R − √δ, so all parts of Lemma 2 apply to it.

*Margin of ξ¹.* Let M(r) = g(λr) − λru. Taking s = 0 in g gives
g(λr) ≥ α, so M(r) ≥ α − λ|r| ≥ α/2 for |r| ≤ σ. For σ ≤ r ≤ 1,
Lemma 1(b) gives g(λr) = λrφ(λr) ≥ λrφ, so M(r) ≥ λr(φ − u) ≥
λσ(φ − u) when u ≥ 0, and M(r) ≥ α when u < 0. Hence
μ₀ := min_{r∈I} M(r) ≥ ½ min(α, α(φ − u), 2λ(φ − u)) > 0.

*A uniform bound on the noise.* Let Σ(r) = Σ_{μ≥2} p_μ(r) ζ^μ. By
Lemma 2(d), on a whp event max_μ p_μ(r) ≤ e^{−c₀N} for all r ∈ I. Then
E[|Σ(r)|² | c] = Σ_μ p_μ(r)² N(1 − c_μ²) ≤ N e^{−c₀N}. Take a grid G of
mesh e^{−c₀N/4} in I (at most e^{c₀N/3} points). By conditional
Markov and a union bound, Pr[max_{r∈G} |Σ(r)|² > N e^{−c₀N/2}] ≤
|G| e^{−c₀N/2} → 0. Between grid points, |∂_r p_μ(r)| ≤ 2λN p_μ(r), so
|Σ(r) − Σ(r')| ≤ 4λN√N |r − r'| (using |ζ^μ| ≤ √N). Hence whp

sup_{r∈I} |Σ(r)| ≤ √N (e^{−c₀N/4} + 4λN e^{−c₀N/4}) ≤ √N e^{−c₀N/5}.   (3.1)

*Induction.* Put ε_t = |e_t|/√N; m₀ = 1, e₀ = 0. Suppose that whp
m_t ∈ I, |m_t − r_t| ≤ ρ_t with ρ_t → 0 as δ → 0, and ε_t ≤ e^{−a_tN}.
Write W_ν = w_ν(x_t). Since x_t = m_t x₀ + e_t,

λ⟨x_t, ξ^ν⟩ = λm_tNc_ν + β_ν,  |β_ν| ≤ λ√N|e_t| = λNε_t.

So for μ ≥ 2, W_μ = p_μ(m_t) e^{β_μ} / (Σ_{ν≥2} p_ν(m_t) e^{β_ν} +
e^{λm_tNu+β₁}/Z(λm_t)), and with Lemma 2(b),
W₁ ≤ e^{2λNε_t} e^{λm_tNu}/Z(λm_t) ≤ e^{2λNε_t} e^{−N(M(m_t) − δ)} ≤
e^{−μ₀N/2} for δ < μ₀/4 and N large. Moreover
Σ_{μ≥2} |W_μ − p_μ(m_t)| ≤ 2(e^{2λNε_t} − 1) + 2W₁ ≤ 8λNε_t + 2W₁.

Now x_{t+1} = Σ_ν W_ν ξ^ν = m_{t+1} x₀ + e_{t+1} with

m_{t+1} = Σ_{μ≥2} W_μ c_μ + W₁u,  e_{t+1} = Σ_{μ≥2} W_μ ζ^μ + W₁ζ¹.

By (3.1), |e_{t+1}| ≤ |Σ(m_t)| + √N(8λNε_t + 2W₁) + √N W₁, so
ε_{t+1} ≤ e^{−c₀N/5} + 8λN e^{−a_tN} + 3e^{−μ₀N/2} ≤ e^{−a_{t+1}N} with
a_{t+1} = ½ min(c₀/5, a_t, μ₀/2). And
|m_{t+1} − ⟨c⟩_{λm_t}| ≤ 8λNε_t + 3W₁ → 0, while by Lemma 2(c)
|⟨c⟩_{λm_t} − s*(λm_t)| ≤ ω(δ), and s*(λm_t) is within m(λρ_t) of
s*(λr_t) = r_{t+1}. So |m_{t+1} − r_{t+1}| ≤ ρ_{t+1} := ω(δ) + m(λρ_t) + o(1),
which tends to 0 as δ → 0. Finally m_{t+1} ≤ max_μ c_μ + W₁ ≤ b + 2δ < 1,
and m_{t+1} ≥ r_{t+1} − ρ_{t+1} ≥ −σ for δ small, so m_{t+1} ∈ I. (At
t = 0, m₀ = 1 ∈ I and e₀ = 0 exactly.) The bound on W₁ used
2λNε_t ≤ 1, true for N large since ε_t ≤ e^{−a_tN}, and the bound on
Σ|W_μ − p_μ| used e^{2x} − 1 ≤ 4x for 0 ≤ x ≤ ½.

*Energy.* e_t ⊥ x₀ (every ζ^μ is), so |x_t|²/N = m_t² + ε_t², and
F(x_t) = log(Z(λm_t)·Σ_{μ≥2} p_μ e^{β_μ} + e^{λm_tNu+β₁}) =
log Z(λm_t) + O(λNε_t) + log(1 + O(e^{−μ₀N/2})). With Lemma 2(b) and the
continuity of g, E(x_t)/N = ½m_t² − g(λm_t)/λ + O(δ/λ) + o(1) →
e_ray(r_t) as δ → 0. Since δ is arbitrary, the convergences hold in
probability. ∎

### 3.3 The energy barrier

**Theorem B1.** Suppose λ < λ_c, u < φ < 1 and e_∞ < −½, that is,
λ < 2α if λ ≤ 1, and 1 + log λ < 2α if λ > 1. Then there is η₀ > 0 with
Pr[D_N ≥ η₀] → 1.

*Proof.* r_t → r_∞ and e_ray is continuous, so e_ray(r_{t₀}) < −½ − 2τ for
some t₀ and some τ > 0. By Proposition 5, whp E(x_{t₀}) < −N/2 − τN <
−N/2 − (log 2)/λ. Take η₀ = (1 − φ)/4 and δ = (1 − φ)/2 in Lemma 4; by
(2.1) its hypothesis holds whp. Lemma 3 then gives E(x_t) ≤ E(x_{t₀}) for
t ≥ t₀, so no such x_t lies within η₀√N of ξ¹. For the finitely many
t < t₀, Proposition 5 gives |x_t − ξ¹|²/N = m_t² + ε_t² − 2⟨x_t, ξ¹⟩/N + 1
→ r_t² − 2r_tu + 1 ≥ 1 − u² in probability (⟨x_t, ξ¹⟩/N = m_tu + O(ε_t)),
so after shrinking η₀ below √(1 − u²)/2 every iterate stays at distance at
least η₀√N from ξ¹. ∎

### 3.4 Contraction near the origin when λ < 1

Let G(z) = log Σ_μ e^{⟨z,ξ^μ⟩} for z ∈ ℝᴺ (so F(x) = G(λx)), and
ĝ(κ) = sup_{|s|<1} {κs + ½ log(1 − s²)} for κ ≥ 0. Then ĝ is convex and
C¹ with ĝ'(κ) = σ(κ) := (−1 + √(1 + 4κ²))/(2κ) ≤ κ, ĝ(0) = 0, and
ĝ(κ) ≤ κ²/2 (because ½log(1 − s²) ≤ −s²/2).

**Lemma 6 (uniform free energy near the origin).** Let
κ₀ = ½ min(α, √(α/2)) and δ > 0. Whp, |G(z) − αN − Nĝ(|z|/√N)| ≤ δN for
all z with |z| ≤ κ₀√N.

*Proof.* Fix z with |z| = κ√N, κ ≤ κ₀. The terms X_μ = e^{⟨z,ξ^μ⟩} are
i.i.d., 0 < X_μ ≤ e^{κN}, with EΣX = P E X = e^{N(α + ĝ(κ)) + o(N)} and
Var ΣX ≤ P E X² = e^{N(α + ĝ(2κ)) + o(N)} by Laplace's method on (1.1),
uniformly in κ ≤ κ₀. Bernstein's inequality with deviation t = ½EΣX gives
Pr[|ΣX − EΣX| > t] ≤ 2 exp(−min(t²/(4 Var), 3t/(4e^{κN}))). The exponents
are N(α + 2ĝ(κ) − ĝ(2κ)) ≥ N(α − 2κ²) ≥ Nα/2 and N(α + ĝ(κ) − κ) ≥
N(α − κ) ≥ Nα/2 up to o(N), so the failure probability is
≤ exp(−e^{αN/3}) for N large. A δ-net of the ball {|z| ≤ κ₀√N} in the
metric |·|/√N has at most (3κ₀/δ + 1)ᴺ points, so the bound holds on the net
whp. Finally |∇G| ≤ √N, so G moves by at most δN between a point and its
net neighbour, and ĝ is uniformly continuous on [0, κ₀]. Adjusting δ by a
constant factor gives the claim. ∎

**Lemma 7 (invariant small ball).** Suppose λ < 1. There is ρ > 0 such
that whp T maps the ball B₀ = {|x| ≤ ρ√N} into itself.

*Proof.* Let x ∈ B₀ with |x| = ρ'√N, ρ' ≤ ρ, and y ∈ S. Since G is convex
and ⟨T(x), y⟩ is the derivative of θ ↦ G(λx + θy) at θ = 0, for θ > 0,

⟨T(x), y⟩ ≤ (G(λx + θy) − G(λx))/θ.

Take θ = √(2δ) and suppose λρ + θ ≤ κ₀. Then |λx + θy| ≤ (λρ' + θ)√N, and
since ĝ is increasing, Lemma 6 gives
⟨T(x), y⟩/N ≤ (ĝ(λρ' + θ) − ĝ(λρ') + 2δ)/θ ≤ ĝ'(λρ' + θ) + 2δ/θ ≤
λρ' + θ + 2δ/θ = λρ' + 2√(2δ). Taking y = √N T(x)/|T(x)|,
|T(x)|/√N ≤ λρ + 2√(2δ). Choose ρ = κ₀/2 and δ with 2√(2δ) ≤ (1 − λ)ρ and
√(2δ) ≤ κ₀/2; then |T(x)| ≤ ρ√N. ∎

**Theorem B2.** Suppose λ < min(1, λ_c) and u < φ < 1. Then
Pr[D_N ≥ ½] → 1.

*Proof.* Take ρ as in Lemma 7 and shrink it to ρ ≤ ½. Since λ ≤ 1, r_t ↓ 0,
so r_{t₀} < ρ/2 for some t₀. By Proposition 5, whp
|x_{t₀}| ≤ (|m_{t₀}| + ε_{t₀})√N ≤ ρ√N. By Lemma 7, |x_t| ≤ ρ√N for all
t ≥ t₀, so |x_t − ξ¹| ≥ (1 − ρ)√N ≥ √N/2. The finitely many t < t₀ are
handled as at the end of the proof of Theorem B1, so all iterates stay at
distance at least min(½, √(1 − u²)/2)√N from ξ¹; D_N ≥ ½ needs only
t ≥ t₀. ∎

Theorems B1 and B2 together prove the failure side in

R_B = {λ < min(1, λ_c)} ∪ {1 ≤ λ < λ_c and 1 + log λ < 2α}.

With Theorem A this settles the conjecture, both sides, for every (α, λ) in
R_B with φ < 1. For λ < 1 the second set adds nothing, and λ_c < 1 exactly
when α < α₁ ≈ 0.2406 (the root of b e^{2α} = 1), so for α < α₁ the whole
non-condensed retrieval regime is covered.

## 4. What stays open, and why

1. **The condensed regime λ ≥ λ_c** (φ = b). Here the first step lands on a
   random mixture of the few patterns with the largest overlap with x₀,
   with Poisson–Dirichlet-like weights, not on the ray r₁x₀, so
   Proposition 5 does not apply. A heuristic second step: if x₁ ≈ Σ_j w_j ξ^j
   over the top patterns, the overlap of x₁ with the top pattern j* is about
   b² + w*(1 − b²), while the best overlap of any other pattern with x₁ is
   about b q with q² = b² + (1 − b²)Σw_j², and
   (b² + w*(1 − b²))² − b²q² ≥ (1 − b²) b² w* > 0, so the second step should
   select j* and the iterates should converge to ξ^{j*} ≠ ξ¹, at distance
   about √(2 − 2bu) from ξ¹. Making this rigorous needs the joint law of the
   top weights and control of the bulk after a data-dependent first step;
   we have not done it.
2. **The window 1 ≤ λ < λ_c with 1 + log λ ≥ 2α.** The ray converges to the
   spurious state r*x₀, whose energy e_∞ is at or above that of the pattern,
   so the barrier argument fails, and the transverse linearization of the
   ray map at r* has eigenvalue about 1 (the softmax Jacobian there is
   λ(1 − r*²) = 1 in the directions of the noise), so a contraction argument
   like Lemma 7 does not apply either. Proposition 5 shows the iterates stay
   near the ray for every fixed number of steps; whether they leave it later
   is open.
3. Finite-size effects are strong (Section 5 of METHODS.md and
   check-output.json): at N ≈ 50 the empirical boundary sits near φ in the
   two non-condensed cases we simulated, but the asymptotic regime with
   P = e^{αN} is out of reach of direct simulation.
