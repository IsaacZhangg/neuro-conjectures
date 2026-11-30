# Proofs

Natural logarithms throughout. N → ∞; c = ⌊log N⌋, M = ⌊αN²/(log N)²⌋ with
α > 0 fixed, and 0 ≤ ρ < 1 fixed. Put

- n = M − 1, the number of messages other than S₁;
- r = c − ⌊ρc⌋ = |R|, so (1 − ρ)c ≤ r ≤ (1 − ρ)c + 1;
- b_N = M c(c − 1)/N² and q_N = 1 − exp(−b_N);
- q = 1 − e^{−α} and α_ρ = −log(1 − e^{−1/(1−ρ)}), so that
  α < α_ρ ⟺ 1 + (1 − ρ) log q < 0.

Since c/log N → 1 and M/(αN²/(log N)²) → 1, b_N → α and q_N → q.
"o(1)" means a quantity tending to 0 as N → ∞, uniformly in everything else
that is not fixed (the sets I, R, S₁ below).

## 1. The decoder

**Lemma 1.** Let R ⊆ S₁ be nonempty. For i ∉ S₁ let A_i be the event that for
every j ∈ R some μ ≥ 2 has {i, j} ⊆ S_μ. Then

T(R) = S₁ ∪ {i ∉ S₁ : A_i}.

In particular T(R) = S₁ if and only if W := #{i ∉ S₁ : A_i} = 0.

*Proof.* J takes values in {0, 1}, so h_i = Σ_{j∈R} J_ij ≤ |R| for every i.
For i ∈ S₁ and j ∈ R ⊆ S₁, the message S₁ contains both (including i = j), so
J_ij = 1 and h_i = |R|. Hence max_k h_k = |R| and T(R) = {i : J_ij = 1 for all
j ∈ R}. This contains S₁. For i ∉ S₁ no pair {i, j} lies in S₁, so J_ij = 1
iff some μ ≥ 2 has {i, j} ⊆ S_μ, and i ∈ T(R) iff A_i holds. ∎

The erased set enters only through R. The proofs below condition on S₁ and R
and use only that |R| = r and that S₂, …, S_M are i.i.d. uniform c-subsets
independent of (S₁, R). So all results hold for **any** erasure rule of the
form R = φ(S₁, U), with φ deterministic, R ⊆ S₁, |R| = r, and U a random
variable independent of (S₂, …, S_M), not only for uniform erasures.

## 2. Joint probabilities of spurious neurons

Fix m ≥ 1. For a set I of m neurons outside S₁ write A_I = ∩_{i∈I} A_i.

**Proposition 2.** For each fixed m ≥ 1,

Pr[A_I | S₁, R] = q_N^{mr} (1 + o(1)),

uniformly in S₁, R (|R| = r) and I (|I| = m, I ∩ S₁ = ∅).

Uniformity is automatic: the law of S₂, …, S_M is invariant under
permutations of the neurons, so Pr[A_I | S₁, R] depends only on N, c, M, m
and r.

The proof compares the n fixed-weight messages with a Poisson number of them.

**Poissonization.** Write Pr_k for the law of k i.i.d. uniform c-subsets
(the messages other than S₁), and Pr_{Π_λ} for the mixture in which their
number K is Poisson(λ), independent of the subsets. Couple all counts by
taking the first k terms of one i.i.d. sequence. A_I is an increasing event:
adding messages cannot destroy it. So Pr_k[A_I] is nondecreasing in k, and
for λ₋ < n < λ₊

Pr_{Π_{λ₋}}[A_I] − Pr[Poi(λ₋) > n] ≤ Pr_n[A_I] ≤ Pr_{Π_{λ₊}}[A_I] + Pr[Poi(λ₊) < n].

Take λ± = n(1 ± n^{−1/3}). The Poisson tail bound
Pr[|Poi(λ) − λ| ≥ x] ≤ 2exp(−x²/(2(λ + x))) gives both error terms
≤ 2exp(−n^{1/3}/5) for large n. Since n ≥ N^{1.9} for large N, this is
ε_N := 2exp(−N^{0.6}), smaller than any power of N.

By the colouring (thinning) property of a Poisson process, the numbers of
messages of Π_λ falling in disjoint classes of c-subsets are independent
Poisson variables, with means λ times the probabilities of the classes.

**Classes.** Let B = I ∪ R (|B| = m + r). For x ∈ I and j ∈ R let
C_{x,j} = {S : S ∩ B = {x, j}}, with probability

σ := Pr[S ∩ B = {x, j}] = C(N − m − r, c − 2)/C(N, c)

for a uniform c-subset S (the same for all x, j). Let Q be the class of
S with |S ∩ I| ≥ 1, |S ∩ R| ≥ 1 and (|S ∩ I|, |S ∩ R|) ≠ (1, 1). Messages
outside these classes contain no pair {x, j} with x ∈ I, j ∈ R and do not
affect A_I. Write N_{x,j} for the number of messages of Π_λ in C_{x,j}. The
N_{x,j} are i.i.d. Poisson(λσ) and independent of the messages in Q.

For x ∈ I let V_x = {j ∈ R : some message of Π_λ in Q contains x and j}.
Then

A_I = ∩_{x∈I} ∩_{j∈R∖V_x} {N_{x,j} ≥ 1}.

**Lower bound.** A_I ⊇ {N_{x,j} ≥ 1 for all x, j}, so

Pr_{Π_λ}[A_I] ≥ (1 − e^{−λσ})^{mr}.

**Upper bound.** Put p = 1 − e^{−λσ} and θ = 1/p (λ = λ±). Conditionally on the messages
in Q, independence of the N_{x,j} gives Pr[A_I | Q] = p^{Σ_x (r − |V_x|)}. For
a message S in Q let w(S) = |S ∩ I| · |S ∩ R|; then Σ_x |V_x| ≤ L := Σ_{S∈Q}
w(S), the sum over messages of Π_λ in Q. So

Pr_{Π_λ}[A_I] ≤ p^{mr} E[θ^L] = p^{mr} exp(λ E[(θ^{w(S)} − 1) 1{S ∈ Q}]),

the last step being the moment generating functional of a Poisson process
(Campbell's formula). For a uniform c-subset S and a fixed set of k neurons,
Pr[S contains it] = (c)_k/(N)_k ≤ (c/N)^k, so

Pr[|S ∩ I| = a, |S ∩ R| = b] ≤ C(m, a) C(r, b) (c/N)^{a+b}.

Take λ ≤ 2n ≤ 2αN²/c² (as c ≤ log N). Using Σ_{b≥1} C(r, b) y^b ≤ e^{ry} − 1
≤ 2ry and Σ_{b≥2} C(r, b) y^b ≤ e^{ry} − 1 − ry ≤ (ry)² for 0 ≤ ry ≤ 1:

- terms with a = 1, b ≥ 2: at most 2α (N²/c²) · m (c/N) · (rcθ/N)²
  = 2α m r² c θ²/N;
- terms with a ≥ 2, b ≥ 1: at most Σ_{a=2}^{m} 2α (N²/c²) C(m, a) (c/N)^a ·
  2r c θ^a/N ≤ 4α 2^m θ^m r c/N.

Here θ is bounded, since λ±σ → α > 0 (computed in the next paragraph) and
so p → q > 0; m is fixed and r, c ≤ log N, so
λ E[(θ^w − 1) 1{S ∈ Q}] ≤ C_m (log N)³/N → 0 and E[θ^L] = 1 + o(1).

**The rate λσ.** σ = c(c − 1)/(N(N − 1)) · Π_{t=0}^{c−3} (N − m − r − t)/(N − 2 − t),
and the product lies in [1 − (m + r)c/(N − c), 1]. Hence
nσ = b_N (1 + O(c²/N)) (the factors n/M and N/(N − 1) are 1 + O(1/N)), and
λ±σ = b_N (1 + η) with |η| = O(c²/N + n^{−1/3}) = O(N^{−0.6}). Since
b_N → α > 0, p± := 1 − exp(−λ±σ) = q_N (1 + O(η)), and

p±^{mr} = q_N^{mr} (1 + O(r η)) = q_N^{mr} (1 + o(1)).

**Conclusion.** Combining,

q_N^{mr}(1 + o(1)) − ε_N ≤ Pr[A_I | S₁, R] ≤ q_N^{mr}(1 + o(1)) + ε_N.

Finally q_N^{mr} ≥ (q/2)^{m(log N + 1)} for large N, a fixed negative power of
N, while ε_N is smaller than every power of N. So ε_N = o(q_N^{mr}). ∎

## 3. The threshold

Let μ_N := E[W] = (N − c) Pr[A_i] and ν_N := (N − c) q_N^r. By Proposition 2
with m = 1, μ_N = ν_N (1 + o(1)).

**Lemma 3.** log ν_N = (1 + (1 − ρ) log q + o(1)) log N.

*Proof.* log ν_N = log N + O((log N)/N) + r log q_N, with r = (1 − ρ) log N +
O(1) and log q_N = log q + o(1). ∎

**Theorem A.** For every fixed 0 ≤ ρ < 1:
lim Pr[T(R) = S₁] = 1 if 0 < α < α_ρ, and = 0 if α > α_ρ.

*Proof.* By Lemma 1, Pr[T(R) ≠ S₁] = Pr[W ≥ 1].

α < α_ρ: then 1 + (1 − ρ) log q < 0, so ν_N → 0 by Lemma 3, and
Pr[W ≥ 1] ≤ E[W] = μ_N → 0.

α > α_ρ: then ν_N → ∞. By Proposition 2 with m = 2, conditionally on S₁, R,

E[W(W − 1)] = Σ_{i≠k} Pr[A_i ∩ A_k] = (N − c)(N − c − 1) q_N^{2r}(1 + o(1))
= ν_N² (1 + o(1)) = μ_N² (1 + o(1)).

So Var W = E[W(W − 1)] + μ_N − μ_N² = o(μ_N²) + μ_N, and by Chebyshev
Pr[W = 0] ≤ Var W/μ_N² → 0. The bounds are uniform in S₁, R, so they hold
unconditionally. ∎

## 4. A Poisson law for the spurious neurons

**Theorem B.** For every fixed α > 0 and 0 ≤ ρ < 1,

Pr[T(R) = S₁] = exp(−ν_N) + o(1),  ν_N = (N − c)(1 − exp(−M c(c − 1)/N²))^r.

Moreover, along any subsequence on which ν_N → ν ∈ (0, ∞), the number
|T(R) ∖ S₁| = W of spurious neurons converges in law to Poisson(ν).

*Proof.* Work conditionally on S₁, R (all bounds are uniform). By
Proposition 2, for each fixed m the factorial moment

E[(W)_m] = Σ_{distinct i₁,…,i_m ∉ S₁} Pr[A_{i₁} ∩ … ∩ A_{i_m}]
= (N − c)_m q_N^{mr} (1 + o(1)) = ν_N^m (1 + o(1)).

It suffices to show that every subsequence has a further subsequence along
which Pr[W = 0] − exp(−ν_N) → 0. Pass to a subsequence with ν_N → ν ∈ [0, ∞].
If ν = 0: Pr[W ≥ 1] ≤ E W → 0 and exp(−ν_N) → 1. If ν = ∞: the second-moment
argument of Theorem A gives Pr[W = 0] → 0 = lim exp(−ν_N). If 0 < ν < ∞:
E[(W)_m] → ν^m for every m; these are the factorial moments of Poisson(ν),
which is determined by its moments, so W → Poisson(ν) in law (method of
moments) and Pr[W = 0] → e^{−ν}. ∎

## 5. Exactly at the threshold

**Corollary C.** Let α = α_ρ. Write log N = c + f with f ∈ [0, 1), and
e = ρc − ⌊ρc⌋ ∈ [0, 1). With q = e^{−1/(1−ρ)} and κ = α_ρ e^{−α_ρ}/q,

log ν_N = G(f, e) + o(1),  G(f, e) = f − e/(1 − ρ) − (1 − ρ) κ (2f + 1).

Hence, for every 0 ≤ ρ < 1,

0 < exp(−e^{1}) ≤ liminf Pr[T(R) = S₁] ≤ limsup Pr[T(R) = S₁]
≤ exp(−exp(−1/(1 − ρ) − 3(1 − ρ)κ)) < 1,

and Pr[T(R) = S₁] has no limit as N → ∞.

*Proof.* Write L = log N. M = αN²/L² − δ with δ ∈ [0, 1), so
b_N = α c(c − 1)/L² + O(c²/N²) and c(c − 1)/L² = (L − f)(L − f − 1)/L²
= 1 − (2f + 1)/L + O(1/L²). So b_N = α − α(2f + 1)/L + O(1/L²), and since
d(log(1 − e^{−b}))/db = e^{−b}/(1 − e^{−b}),
log q_N = log q − κ(2f + 1)/L + O(1/L²). Next r = c − ⌊ρc⌋ = (1 − ρ)c + e, so
r log q = −r/(1 − ρ) = −c − e/(1 − ρ) = −L + f − e/(1 − ρ), and
r κ(2f + 1)/L = (1 − ρ)κ(2f + 1) + O(1/L). With log(N − c) = L + o(1):

log ν_N = L + r log q_N + o(1) = f − e/(1 − ρ) − (1 − ρ)κ(2f + 1) + o(1).

For f, e ∈ [0, 1), G ≤ 1 and G ≥ −1/(1 − ρ) − 3(1 − ρ)κ, which with Theorem B
gives the liminf and limsup bounds.

No limit: G is the restriction to [0, 1)² of an affine function, also called
G, so log ν_N − G(f, e) → 0 along any sequence of N. Fix a sequence of
integers c → ∞ along which {ρc} converges to some e₀ ∈ [0, 1] (a limit point
of {ρc}). For each such c the values f = log N − c over the integers
N ∈ [e^c, e^{c+1}) have gaps at most 1/⌈e^c⌉, so for any f₀, f₁ ∈ [0, 1)
there are N_c, N′_c with that c and with f → f₀, f → f₁ respectively. Along
these two sequences Pr[T(R) = S₁] → exp(−exp G(f₀, e₀)) and
exp(−exp G(f₁, e₀)). G is affine in f with slope s = 1 − 2(1 − ρ)κ and affine
in e with slope −1/(1 − ρ) ≠ 0.

- If s ≠ 0, f₀ ≠ f₁ with the same e₀ give two different limits.
- If s = 0, then ρ ≠ 0: at ρ = 0, κ = α₀ e^{−α₀}/e^{−1} = α₀(e − 1) ≈ 0.788
  (α₀ = −log(1 − e^{−1}) ≈ 0.4587), so s ≈ −0.58. For 0 < ρ < 1 the sequence
  {ρc} has at least two limit points (it is dense in [0, 1) for irrational ρ,
  and takes each value k/b infinitely often for ρ = a/b in lowest terms,
  b ≥ 2), and G depends on e with coefficient −1/(1 − ρ) ≠ 0, so two limit
  points e₀ give two different limits.

In both cases the limit set of Pr[T(R) = S₁] has at least two points. ∎

## 6. Remarks

- The proof never uses independence of coordinates within a message. The
  dependence the source points to is handled by conditioning on S₁ and R
  (which makes the events A_i functions of the other messages only) and by
  Poissonizing the number of those messages, which makes the counts N_{x,j}
  exactly independent; the overlapping class Q costs a factor 1 + o(1).
- The rate of convergence is slow: by Lemma 3, μ_N = N^{1 + (1−ρ) log(1 − e^{−α}) + o(1)}.
  At α = 0.8α₀ (ρ = 0) the leading exponent is about −0.18; the exact value
  in check-output.json is μ_N ≈ 0.0022 at N = 10¹² (smaller than N^{−0.18}
  because q_N < q and r < log N at finite N).
- Heuristic, not proved here: for other message sizes c = c_N one expects
  the same mechanism, with the transition where N (1 − e^{−b_N})^{r} crosses
  1, which needs b_N = M c(c − 1)/N² to depend on N unless c is of order
  log N. Only the stated case is claimed.
