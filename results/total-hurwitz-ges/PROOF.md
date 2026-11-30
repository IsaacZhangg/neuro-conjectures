# Proof: total Hurwitzness does not imply global exponential stability

Notation: f(x) = −x + [Wx + d]₀ᵐ, with the clip applied entrywise; τ = 1 (for
other τ > 0, rescale time). ‖·‖∞ is the max norm. Numbers in **bold** come
from the exact checks (`exact_checks.py`) or the ball-arithmetic certificate
(`cone_certificate.py`), both run by `check.py`.

## Theorem 1

Let

    W = [[ 9/10, −2,   1/10],
         [ 2,     9/10, −5 ],
         [ −10,   5,    −3 ]],      d = (51/50, −7/20, −1/2),

and take either m = (∞, ∞, ∞) (ReLU) or m = (1, 1, 1). Then

1. every nonempty principal submatrix of −I+W is Hurwitz;
2. Assumption 1 holds;
3. x* = (1/5, 1/2, 0) is the only equilibrium;
4. x* is not Lyapunov stable. For every ε ∈ (0, 1/40] the admissible start
   x(0) = x* + ε(1 − 3s₀, 2, 10s₀), s₀ = 3/200, satisfies
   ‖x(0) − x*‖∞ = 2ε, and its trajectory reaches ‖x(t) − x*‖∞ = 1/20 at
   some finite t.

Hence there are no C ≥ 1, α > 0 with ‖x(t) − x*‖ ≤ C e^{−αt}‖x(0) − x*‖ for
all admissible x(0): taking 2εC < 1/20 (after converting norms, a factor √3
for the Euclidean norm) contradicts item 4. The sufficiency direction of
Nozari–Cortés Conjecture IV.10 is false, with or without caps.

## Step 1: exact facts (items 1 to 3)

- **Total Hurwitzness.** The principal minors of I − W are 1/10, 1/10, 4
  (singletons), 401/100, 7/5, 127/5 (pairs) and 2941/25 (whole matrix). The
  1×1 blocks of −I+W are −1/10, −1/10, −4. The 2×2 blocks have trace −1/5,
  −41/10, −41/10 (all negative) and determinant equal to the pair minors
  (positive). For the 3×3 matrix, the characteristic polynomial
  s³ + a₂s² + a₁s + a₀ has a₂ = 21/5, a₁ = 401/100 + 7/5 + 127/5 = 3081/100,
  a₀ = 2941/25, all positive, and a₂a₁ = 64701/500 > a₀ = 58820/500. Routh–Hurwitz gives all eigenvalues in the open left half
  plane. (Floating-point eigenvalues for reference: −1/10 ± 2i for the
  first pair block, −0.1268 ± 5.4583i and −3.946 for the whole matrix.)
- **Assumption 1.** det W = −9003/100 ≠ 0, and det(I − ΣW) for the 8 binary
  diagonal Σ are the principal minors above together with 1, all nonzero.
- **Uniqueness.** Item 1 makes I − W a P-matrix, which already gives a
  unique equilibrium for every d (Nozari–Cortés, via the linear
  complementarity problem). `exact_checks.py` also confirms it directly: all
  2³ (ReLU) and 3³ (caps) activation patterns are solved in exact
  arithmetic, and the only consistent solution is x* = (1/5, 1/2, 0), whose
  inputs are Wx* + d = (1/5, 1/2, 0). Neurons 1 and 2 are strictly inside the
  linear range; neuron 3 sits exactly on its threshold.

## Step 2: local reduction to a homogeneous switching system

Write x = x* + y. The rows of W have ℓ¹ norms 3, 79/10 and 18. If
‖y‖∞ ≤ 1/20, then the inputs satisfy

- neuron 1: 1/5 + W₁·y ∈ [1/20, 7/20] ⊂ (0, 1),
- neuron 2: 1/2 + W₂·y ∈ [21/200, 179/200] ⊂ (0, 1),
- neuron 3: w·y ∈ [−9/10, 9/10] ⊂ (−1, 1), where w = W₃ = (−10, 5, −3),

and x ∈ [0, 1]³ as long as y₃ ≥ 0. So on this ball, for ReLU and for caps 1,
f(x* + y) = F(y) with

    F(y) = M_on y   if w·y ≥ 0,     F(y) = M_off y   if w·y ≤ 0,

where M_on = −I + W and M_off is M_on with its third row replaced by
(0, 0, −1). (Neurons 1 and 2 are linear: −(x*ᵢ + yᵢ) + x*ᵢ + Wᵢ·y. Neuron 3:
−y₃ + [w·y]₊, since x*₃ = 0 and w·x* + d₃ = 0.) The two formulas agree on
w·y = 0, so F is continuous, piecewise linear and globally Lipschitz; its
solutions are unique. F is positively homogeneous: F(cy) = cF(y) for c > 0,
so if z(t) solves z' = F(z) then so does cz(t).

Both M_on (eigenvalues −0.127 ± 5.458i, −3.946) and M_off (−1/10 ± 2i, −1) are
Hurwitz. The instability below comes from the switching, as in the classical
examples of continuous bimodal piecewise-linear systems with two Hurwitz modes
and an unstable origin (Carmona, Freire, Ponce and Torres 2005, 2006).

The half-space y₃ ≥ 0 is forward invariant for z' = F(z): on y₃ = 0 the third
component of F is [w·y]₊ ≥ 0. So trajectories of the homogeneous system that
start with y₃ ≥ 0 correspond to admissible network states while they stay in
the ball.

## Step 3: the certified return map

Let u = (1, 2, 0) and v = (−3, 0, 10); both satisfy w·u = w·v = 0. Define the
cross-section Σ = {u + s v : s ∈ [1/100, 1/50]} in the switching plane
w·y = 0. Every point of Σ has y₃ = 10s > 0 and second coordinate 2.

**Lemma 2 (computer-assisted).** For every s ∈ [1/100, 1/50], the solution
z(t) of z' = F(z), z(0) = u + s v, satisfies: there are t₁ ∈ (0.4633, 0.4729)
and t₂ ∈ (1.9867, 2.0001) such that w·z(t) > 0 on (0, t₁), w·z(t) < 0 on
(t₁, t₁ + t₂), and

    z(t₁ + t₂) = λ (u + s′ v)   with   s′ ∈ [0.01319, 0.01332] ⊂ [1/100, 1/50]
                                 and   λ > **1.3612** > 13/10.

*Proof.* The cross-section is split into 100 pieces; each is handled with
Arb ball arithmetic at 200 bits (`cone_certificate.py`). For a piece, let
Y be the ball of all y = u + s v with s in the piece.

1. ON phase. Since w·y = 0, g(t) := w·e^{M_on t}y = t·h(t) with
   h(t) = w·φ₁(M_on t)M_on y and φ₁(A) = Σ_{k≥0} A^k/(k+1)!; φ₁(M_on t) is the
   top-right block of the exponential of the 6×6 block matrix [[M_on t, I], [0, 0]]. The
   certificate encloses h over [0, a] by adaptive subdivision in t and shows
   h > 0 there (this includes h(0) = w·M_on y > 0, so the trajectory enters
   the ON side). On the window [a, b] = [t_c − 1/2000, t_c + 1/2000] it shows
   g′(t) = w·M_on e^{M_on t}y < 0 for all t in the window and g(b) < 0. So g
   has exactly one zero t₁ in (0, b], and it lies in (a, b). For t ∈ [0, t₁],
   the curve e^{M_on t}y stays in w·y ≥ 0, where F = M_on, so it is the
   solution (uniqueness).
2. Crossing point. y₁ = e^{M_on t₁}y lies on w·y = 0. It is enclosed by the
   mean-value form y₁ ∈ P Y(t_c) + ([a, b] − t_c)·P D, where Y(t_c) =
   e^{M_on t_c}Y, D encloses M_on e^{M_on t}Y over the window, and P is the
   projection onto the plane w·y = 0 along a fixed vector δ (P z = z −
   (w·z / w·δ)δ). This is valid because y₁ = P y₁ and
   y₁ = Y(t_c) + (t₁ − t_c)Y′(ξ).
3. OFF phase. The same steps with M_off and the opposite sign, from the
   enclosure of y₁ (window half-width 1/200): h < 0 on (0, a′], g′ > 0 on
   the window, g > 0 at its right end. So the first return t₂ to the plane is
   unique and in the window, the trajectory stays in w·y ≤ 0, where F = M_off,
   and y₂ = e^{M_off t₂}y₁ is enclosed as before.
4. Every point of the plane w·y = 0 with positive second coordinate is
   λ(u + s′v) with λ = y₂,₂ / 2 and s′ = y₂,₃ / (5 y₂,₂). The certificate
   shows y₂,₂ > 0, λ > 13/10 and s′ strictly inside [1/100, 1/50] for every
   piece. Recorded bounds: λ ≥ 1.36126, s′ ∈ [0.013193, 0.013313]. ∎

## Step 4: growth along the homogeneous system

Start the homogeneous system at z(0) = u + s₀v with s₀ = 3/200 ∈ Σ. By Lemma 2
and homogeneity, by induction there are times 0 < T₁ < T₂ < … with
T_k − T_{k−1} < 2.48 and

    z(T_k) = Λ_k (u + s_k v),   s_k ∈ [1/100, 1/50],   Λ_k > (13/10)^k.

(Apply Lemma 2 to u + s_{k−1}v and scale by Λ_{k−1}.) The second coordinate of
z(T_k) is 2Λ_k, so ‖z(T_k)‖∞ > 2·(13/10)^k → ∞. Also z₃(t) ≥ 0 for all t by
the invariance of y₃ ≥ 0.

## Step 5: instability of x*

Fix ε ∈ (0, 1/40] and put x̃(t) = x* + εz(t). Then ‖x̃(0) − x*‖∞ = 2ε ≤ 1/20
and x̃(0) ∈ [0, 1]³, so x(0) := x̃(0) is admissible for both ReLU and caps. Let
B = {x : ‖x − x*‖∞ ≤ 1/20} and t_e = sup{t : x̃([0, t]) ⊂ B}. Since
ε‖z(T_k)‖∞ → ∞, t_e < ∞, and by continuity ‖x̃(t_e) − x*‖∞ = 1/20. On
[0, t_e], x̃ stays in B with x̃₃ = εz₃ ≥ 0, so by Step 2
x̃′ = εF(z) = f(x̃) there. The network's vector field f is Lipschitz, so its
solution from x(0) is unique and x = x̃ on [0, t_e]. Hence
‖x(t_e) − x*‖∞ = 1/20. This proves item 4 and the theorem. ∎

## Remarks

1. The argument shows more than the failure of GES: x* is not even Lyapunov
   stable. It is proved for this one d only; the conjecture asks for GES for
   every d, so one d suffices. Whether nearby d also fail is not proved. Numerically they do: in the
   independent review, shifting d₃ by ±0.02 or ±0.05 (which moves x* off the
   threshold) still gave a sustained oscillation, so GES appears to fail on an
   open set of inputs.
2. Simulations (`simulate.py`, guide only, not used above) show that all 8
   random starts in [0, 1]³ end on the same periodic orbit, at distance about
   0.112 from x*, with x₃ between 0.015 and 0.125. The caps are not reached on
   it, though narrowly (neuron 2's input peaks near 0.9994), so ReLU and caps
   give the same orbit. The network oscillates even
   though every mode matrix −I + ΣW is Hurwitz and the equilibrium is unique.
3. Nozari, Planas and Cortés (arXiv:2103.00134) use the lack of stable
   equilibria, judged from the stability of switching regions, as a proxy
   for oscillations. This example has an equilibrium that sits only in
   regions whose coefficient matrices are Hurwitz, yet the network
   oscillates; so a Hurwitz region test does not decide whether an
   equilibrium on a switching boundary attracts.
4. Mechanism. The equilibrium sits on neuron 3's threshold. Near it the
   network is a two-mode continuous piecewise-linear system. Each mode is a
   stable focus, but the ON mode turns the state fast through the active
   half-space (about 0.47 time units) while the OFF mode, whose real part
   is only −1/10, takes it once around (about 1.99 time units); the
   combined turn expands by a factor above 1.36.
