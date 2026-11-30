# Proof of Theorem 1

Notation. σ ∈ {−1,+1}ⁿ, E(σ) = Σ_{i<j} X_ij σ_i σ_j, and the field at v is
h_v(σ) = Σ_{u≠v} X_vu σ_u. Flipping v changes E by −2σ_v h_v(σ), so the flip is
strictly improving (strictly raises the cut) exactly when σ_v h_v(σ) > 0.

## 1. Parameters and laws

Fix φ > 1/2 and put

- w = 1/(2φ) ∈ (0, 1), β = 1 − w > 0, ω = β/2;
- Λ = w √(6 n ln n), s = ⌊Λ/ω⌋ + 1;
- f = b = ⌊n/3⌋, a = n − 2⌊n/3⌋ ≥ n/3, m = 2⌊a/(2s)⌋ (an even number).

Split the vertices into F (f vertices), B (b vertices), blocks A_1, …, A_m of
s vertices each, and a rest R of a − ms vertices. Choose n_φ so that for
n ≥ n_φ: m ≥ 2, Λ ≥ ω (so s ≤ 2Λ/ω), ωs ≤ βf, and

  (β/2)⌊n/3⌋ > Λ.                                        (1)

All hold for large n because Λ = O(√(n log n)).

Each X_uv is uniform on [μ_uv − w, μ_uv + w], independently, with means

| pair | μ |
| :-- | :-- |
| F – A_i | β |
| A_i – B | ω(−1)^i |
| F – B | −ωs/f |
| every other pair (inside F, inside B, inside A, between blocks, anything with R) | 0 |

Every |μ| ≤ β = 1 − w (using ω = β/2 and ωs ≤ βf), so each interval lies in
[−1, 1] and each density equals 1/(2w) = φ. Write X_uv = μ_uv + ξ_uv: the ξ
are independent, mean zero, with values in [−w, w].

## 2. The path

Start from σ = +1 everywhere. For j = 1, …, m: flip the vertices of A_j one at
a time (in a fixed order), then flip the vertices of B one at a time (in a
fixed order). F and R never move. The path has

  L = m(s + b) ≥ m b

flips. The sequence of configurations σ^(0), σ^(1), … and the vertices v_t
flipped at each step are fixed in advance, independent of X. Every vertex of
B flips once per round, so after round j the block B is at −1 if j is odd and
+1 if j is even.

## 3. Clean fields

Split h_v(σ) = c_v(σ) + N_v(σ) with c_v = Σ_u μ_vu σ_u and N_v = Σ_u ξ_vu σ_u.

**Lemma A (A-flips).** When a ∈ A_i flips, σ_a = +1 and σ_a c_a ≥ βf − ωb.

*Proof.* F is all +1 and contributes βf. B contributes ω(−1)^i Σ_{b∈B} σ_b,
which is at least −ωb. All other means at a are 0. ∎

**Lemma B (parity).** Let m be even, 0 ≤ j ≤ m, M_i = −1 for i ≤ j and
M_i = +1 for i > j. Then Σ_{i=1}^m (−1)^i M_i = 2 if j is odd and 0 if j is
even.

*Proof.* Σ_{i=1}^m (−1)^i = 0 since m is even, so the sum equals
−2 Σ_{i=1}^j (−1)^i, and Σ_{i=1}^j (−1)^i is −1 for odd j and 0 for even j. ∎

**Lemma C (B-flips).** During the B-sweep of round j, every b ∈ B that flips
has σ_b c_b = ωs.

*Proof.* At that time A_1, …, A_j are at −1 and the other blocks at +1, and F
is at +1. So c_b = ωs Σ_i (−1)^i M_i − f·ωs/f = ωs(Σ_i(−1)^i M_i − 1), which by
Lemma B is +ωs for odd j and −ωs for even j. Means inside B are 0, so the
partly swept state of B does not matter. Before it flips, b is at +1 in odd
rounds and at −1 in even rounds (Section 2), so σ_b c_b = ωs in both cases. ∎

By (1), βf − ωb = (β/2)⌊n/3⌋ > Λ, and ωs > Λ by the choice of s. So at every
step t the clean margin satisfies σ_{v_t} c_{v_t}(σ^(t)) > Λ.

## 4. Noise

**Lemma D.** With probability at least 1 − 2/n, |N_{v_t}(σ^(t))| < Λ at every
step t of the path.

*Proof.* Fix t. Because σ^(t) and v_t do not depend on X,
N_{v_t}(σ^(t)) = Σ_{u≠v_t} ξ_{v_t u} σ_u^(t) is a sum of n − 1 independent mean
zero terms with values in [−w, w]. Hoeffding's inequality gives
Pr(|N| ≥ Λ) ≤ 2 exp(−2Λ²/((n−1)(2w)²)) ≤ 2 exp(−3 ln n) = 2n^{−3}. The path has
L ≤ n² steps (m ≤ n and s + b ≤ n). A union bound finishes. ∎

## 5. Conclusion

On the event of Lemma D, every step has
σ_{v_t} h_{v_t} ≥ σ_{v_t} c_{v_t} − |N_{v_t}| > Λ − Λ = 0, so every flip of the
path strictly raises the cut. Its length is at least

  m b ≥ (a/s − 2)(n/3 − 1) ≥ (nω/(6Λ) − 2)(n/3 − 1) ≥ n²ω/(36Λ)

for large n, using a ≥ n/3 and s ≤ 2Λ/ω. Since n²ω/(36Λ) =
c_φ n^{3/2}/√(ln n) with c_φ = ω/(36√6 w) = (2φ − 1)/(72√6) > 0, this proves
Theorem 1 (enlarge n_φ if needed). Corollary 2 follows because
c_φ n^{3/2}/√(ln n) exceeds n(φ ln n)^c for all large n, for every fixed c. ∎

## Remarks

1. *Why it works.* The F–A edges hold a reservoir of order n² of energy. Each
   A block is just large enough (s ≍ √(n log n)) that flipping it reverses the
   field on every vertex of B by more than the noise; the alternating signs
   ω(−1)^i make consecutive blocks push B in opposite directions, and the F–B
   bias −ωs/f centres the two field values at ±ωs. So the whole of B
   (≍ n vertices) sweeps back and forth m ≍ √(n/log n) times, each sweep paid
   for by one A block falling toward F.
2. *Any implementation.* The path is one implementation of FLIP: the pivot
   rule "take the next vertex of the prescribed order; if that flip is not
   improving, take any improving vertex" is defined for every realization
   and follows the path on the event of Lemma D.
3. *Growing φ.* The same laws with w = 1/(2φ_n) still work when φ_n grows
   slowly. The path never has more than n² flips, so this refutes the bound
   n(φ_n log n)^c only when φ_n = n^{o(1)}; for φ_n ≥ n^δ the conjectured bound
   is at least n² once c ≥ 1/δ, and this construction says nothing there.
   For φ_n = n^{o(1)} the proof above goes through word for word: it only
   uses Λ ≥ ω and n large, both of which still hold.
4. *What the construction cannot do.* It needs adversarial means. At
   φ = 1/2 the only admissible law is i.i.d. Uniform[−1, 1]; that case stays
   open here (see the numerics in METHODS.md and check-output.json).
