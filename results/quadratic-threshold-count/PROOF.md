# Proof

Notation. Fix n ≥ 1. E = {−1,+1}ⁿ, N = |E| = 2ⁿ, m = mₙ = 1 + n + C(n,2),
and φ(x) = (1, x₁, …, xₙ, x₁x₂, …, xₙ₋₁xₙ) ∈ Rᵐ. M = Mₙ is the matroid on E
represented by the vectors φ(x) over R. A coefficient vector c ∈ Rᵐ defines
the polynomial p_c(x) = ⟨c, φ(x)⟩.

## 1. Tₙ is the number of NBC sets of Mₙ

The hyperplanes φ(x)^⊥, x ∈ E, form a central arrangement A in Rᵐ. They are
pairwise distinct (φ(x) = λφ(y) forces λ = 1 by the first coordinate, then
x = y from the linear coordinates), and the φ(x) span Rᵐ because the 1 + n +
C(n,2) monomials are linearly independent functions on E. A function
g : E → {±1} equals sign p_c with p_c nonzero on E exactly when c lies in the
open region {c : g(x)⟨c, φ(x)⟩ > 0 for all x}, and distinct regions give
distinct functions. So Tₙ = r(A), the number of regions.

By Zaslavsky's theorem r(A) = Σₖ |wₖ|, where wₖ are the Whitney numbers of
the first kind of M, and by Whitney's broken circuit theorem |wₖ| = fₖ, the
number of k-element NBC sets for any fixed linear order of E (a set is NBC if
it contains no broken circuit C ∖ min C, C a circuit). See R. Stanley, An
introduction to hyperplane arrangements, Theorems 2.5 and 4.12. Hence

  Tₙ = Σₖ fₖ.                                                     (1)

The same applied to the uniform matroid U_{m,N} (hyperplanes in general
position) gives Qₙ = 2 Σ_{k<m} C(N − 1, k), the bound of Cover and Schläfli.

## 2. The NBC complex is a cone; the link has monotone face fractions

Fix a linear order with minimum e₀. Every circuit containing e₀ has e₀ as its
minimum, so no broken circuit contains e₀. Hence a set S ∌ e₀ is NBC if and
only if S ∪ {e₀} is NBC, and every NBC set is independent (a circuit inside S
would contain its own broken circuit). Let gₖ be the number of NBC k-sets not
containing e₀. Then

  fₖ = gₖ + gₖ₋₁,   g_m = 0,   Tₙ = 2 Σ_{k<m} gₖ.                       (2)

The NBC sets avoiding e₀ form a simplicial complex Λ on the N − 1 points
E ∖ {e₀}. For a simplicial complex on V vertices with gₖ faces of size k,
(k + 1) gₖ₊₁ ≤ (V − k) gₖ (each (k+1)-face has k + 1 faces of size k below
it, each k-face lies under at most V − k sets of size k + 1; this is the
local LYM inequality). Since (k + 1) C(V, k+1) = (V − k) C(V, k), the
fractions

  qₖ = gₖ / C(N − 1, k)

are nonincreasing in k. (Lean: `face_number_mul_le`,
`face_fraction_antitone_step`.)

## 3. Theorem A: reduction to the top level

Let μₙ = g_{m−1} = f_m be the number of NBC bases of Mₙ (it equals
|χ_{Mₙ}(0)|, the absolute value of the Möbius invariant of the lattice of
flats, and does not depend on the order), and let

  qₙ = μₙ / C(N − 1, m − 1),   ρₙ = (m − 1)/(N − m + 1).

**Theorem A.** For every n, (1 − ρₙ)(1 − qₙ) ≤ 1 − Tₙ/Qₙ ≤ 1 − qₙ. Since
ρₙ → 0, Tₙ/Qₙ → 1 if and only if μₙ / C(2ⁿ − 1, mₙ − 1) → 1.

*Proof.* By (2) and the formula for Qₙ,
Tₙ/Qₙ = Σ_{k<m} wₖ qₖ with weights wₖ = C(N−1, k) / Σ_{j<m} C(N−1, j). All
qₖ ≥ q_{m−1} = qₙ by Section 2, which gives the upper bound on 1 − Tₙ/Qₙ.
For the lower bound, 1 − Tₙ/Qₙ = Σ wₖ (1 − qₖ) ≥ w_{m−1}(1 − qₙ). For k ≤ m−1,
C(N−1, k−1)/C(N−1, k) = k/(N − k) ≤ ρₙ, so Σ_{j<m} C(N−1, j) ≤
C(N−1, m−1)/(1 − ρₙ) and w_{m−1} ≥ 1 − ρₙ when ρₙ < 1, which holds exactly
for n ≥ 5 (ρ₅ = 15/17). When ρₙ ≥ 1 the lower bound is trivial, because
Tₙ ≤ Qₙ. ∎

So the conjecture is equivalent to: for an order whose minimum is a fixed
point e₀, a uniformly random m-subset of the cube containing e₀ is an NBC
basis with probability tending to 1.

Sections 1 and 2 are standard: the NBC sets avoiding the minimum form the
reduced broken circuit complex, and (2) is the identity χ(t) = (t − 1)χ̄(t)
for a central arrangement (Brylawski 1977; Björner 1992; Orlik and Terao).
Theorem A is a short observation from (2) and the local LYM inequality; we
did not find it stated for this matroid.

## 4. Probabilistic form

Choose the order uniformly at random subject to e₀ being first; μₙ does not
depend on the order, so qₙ = P(S ∪ {e₀} is an NBC basis) for S a uniform
random (m−1)-subset of E ∖ {e₀} and an independent uniform order. For
independent S write cl(S) for its closure (the cube points x with φ(x) in the
span of φ(S)), X(S) = cl(S) ∖ S (the extra points: further zeros on E of the
quadric through S), and for e ∈ X(S) let C_e ⊆ S ∪ {e} be the unique circuit
through e. A basis B is NBC iff no e ∉ B is the minimum of its fundamental
circuit C(e, B) (the external-activity description of NBC bases; see
Björner 1992). For B = S ∪ {e₀}, a circuit
C(e, B) that contains e₀ has minimum e₀, so only the e with C(e, B) ⊆ S ∪ {e},
that is e ∈ X(S), can be the minimum. Hence S ∪ {e₀} is an NBC basis iff it
is a basis and no extra point e ∈ X(S) is the minimum of C_e. Given S, the events
"e = min C_e" each have probability 1/|C_e| under the random order. Hence

  1 − qₙ = P(S ∪ {e₀} not a basis) + E[ 1{basis} · P_σ(∃ e ∈ X(S): e = min C_e) ],

and, when X(S) is nonempty, the last conditional probability lies between
max_e 1/|C_e| and min(1, Σ_e 1/|C_e|); it is 0 when X(S) is empty.

**Corollary B (sufficient condition).** If P(m uniformly random distinct cube
points have linearly dependent feature vectors) = o(2⁻ⁿ), then the conjecture
holds. Write p for that probability. A sign flip x ↦ a ⊙ x acts on φ by a
diagonal ±1 matrix, so it is an automorphism of Mₙ, and these flips act
transitively on E. Hence every m-set has the same chance of being dependent
whether or not it is required to contain a given point: P(S ∪ {e₀} is
dependent) = p, and for each e ≠ e₀, P(e ∉ S and S ∪ {e} dependent) ≤ p. So
P(not a basis) = p and, using Lemma C (|C_e| ≥ 8),
E[1{basis} Σ_{e ∈ X(S)} 1/|C_e|] ≤ E[1{S independent} |X(S)|] / 8
≤ (N − m) p / 8. Together, 1 − qₙ ≤ (1 + (N − m)/8) p, which is o(1) when
p = o(2⁻ⁿ). (The condition asks for a singularity bound well below 1/N. The dependent
m-sets that are easiest to find contain a generalized 3-cube, and there are
about 8ⁿ/48 of those, which gives a probability near (8ⁿ/48)(m/N)⁸; this is
o(1/N). No bound of this kind is proved here; see Section 5.)

**Lemma C (no small circuits).** A nonzero f : E → R with Σ_x f(x) χ_T(x) = 0
for every T with |T| < d has at least 2^d nonzero values. With d = 3: every
nontrivial linear dependency among degree-two feature vectors of cube points
uses at least 8 points, so every circuit of Mₙ has at least 8 elements; the 8
points of any generalized 3-cube form a circuit. A generalized 3-cube is the
set of 8 points obtained from a base point by flipping the signs on any union
of three fixed disjoint nonempty blocks of coordinates.

*Proof.* Induction on n. For n = 0 the only point is ∅ and the claim is clear.
Split x = (y, xₙ) and set f±(y) = f(y, ±1). Characters of y of degree < d give
that f₊ + f₋ is orthogonal to degree < d; characters χ_T(y)xₙ with |T| < d − 1
give that f₊ − f₋ is orthogonal to degree < d − 1. If f₊ + f₋ ≠ 0 it has at
least 2^d nonzero values, and each is a nonzero value of f₊ or f₋. Otherwise
f₋ = −f₊ ≠ 0 and f₊ − f₋ = 2f₊ has at least 2^(d−1) nonzero values, so f has
at least 2^d. For a generalized 3-cube with blocks B₁, B₂, B₃, give the
point obtained by flipping the blocks in J ⊆ {1, 2, 3} the weight (−1)^|J|.
For a character χ_T the weighted sum factors as χ_T(base) Π_{i=1}^{3}
(1 − (−1)^{|T ∩ Bᵢ|}), which vanishes as soon as some block meets T in an even
number of coordinates; that holds when |T| ≤ 2. So the 8 points are dependent,
and by the first part every proper subset is independent. ∎ (Lean proves the
support bound, `support_lower_bound` and `circuit_card_ge_eight`, stated for
functions orthogonal to the characters; the 3-cube part is not in Lean.)

**Proposition D (exact small values).** T₃ = Q₃ = 254 (the 8 points of
{±1}³ form one circuit, and only the two parity functions ±x₁x₂x₃ are lost;
Lean proves that x₁x₂x₃ is not one, `parity_not_quadratic_threshold`, and
−x₁x₂x₃ follows by negating p), T₄ = 57,574 (Q₄ = 61,654) and
T₅ = 1,414,120,376 (Q₅ = 2,147,483,648, ratio 0.6585). These are computer
results; see METHODS.md for the methods and cross-checks.

## 5. What is not proved

Theorem A turns the conjecture into one probability, but no bound on that
probability is proved here. Proving qₙ → 1 needs P(S ∪ {e₀} is not a basis)
→ 0 and E[min(1, Σ_e 1/|C_e|)] → 0 for a random (m−1)-subset S, a
singularity estimate for a random m × m matrix whose rows φ(x) carry only n
random bits each. Bounds of this kind are known for matrices with independent
±1 entries (Komlós; Kahn, Komlós and Szemerédi; Tikhomirov), which is how the
degree-one case reduces (Odlyzko 1988, used by Zuev 1989 for the degree-one
count, shows that random ±1 spans contain few other cube points), but not for this structured ensemble.

## 6. Conjectured rate

Let Y be the number of generalized 3-cubes with exactly 7 points in S and the
eighth point outside S ∪ {e₀}. Each such cube makes its eighth point an extra
point with a circuit of size 8, so 1 − qₙ ≥ E[1{Y ≥ 1}] / 8 by Section 4
(the not-a-basis case counts fully). There are
Kₙ = 2^{n−3}(4ⁿ − 3·3ⁿ + 3·2ⁿ − 1)/6 generalized 3-cubes, and
E[Y] = (Kₙ − 8Kₙ/N)·8·C(N − 9, m − 8)/C(N − 1, m − 1) ∼ (8ⁿ/48)·8·(m/N)⁷.
Showing P(Y ≥ 1) ∼ E[Y] would need a second-moment estimate, which we do not
attempt. We conjecture, from the Monte Carlo study in METHODS.md (where the
observed 1 − qₙ is compared with the exact E[Y]/8, not with its asymptotic
form), that these cubes are the main term:

  1 − Tₙ/Qₙ ∼ E[Y]/8 ∼ (8ⁿ/48)(m/N)⁷ ∼ n¹⁴ / (6144 · 16ⁿ).

This would give the conjecture with an explicit rate. It is a conjecture,
not a theorem.
