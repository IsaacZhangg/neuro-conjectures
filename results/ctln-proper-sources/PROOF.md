# Proof: proper sources die in threshold-linear networks

## Setting

A threshold-linear network (TLN) on n ≥ 2 nodes is the ODE

  dx_k/dt = -x_k + [y_k]_+ ,   y_k = θ_k + Σ_{m ≠ k} W_km x_m ,   k = 1, …, n,

with [s]_+ = max(s, 0), W_kk = 0 and initial condition x(0) in the nonnegative
orthant. A CTLN on a simple directed graph G uses θ_k = θ > 0 and, for k ≠ m,
W_km = -1 + ε if m → k in G and W_km = -1 - δ otherwise, with δ > 0 and
0 < ε < δ/(1 + δ) (the legal range). A proper source j of G has no incoming
edges and at least one outgoing edge.

## Results

**Theorem 1 (Curto–Morrison Open Question 13).** In a CTLN with legal
parameters, if j is a proper source then x_j(t) → 0 as t → ∞ for every initial
condition in the nonnegative orthant.

Theorem 1 follows from a more general statement about TLNs.

**Theorem 2.** Fix δ > 0. Consider a TLN with W_kk = 0 and
-1 - δ ≤ W_km ≤ 0 for all k ≠ m. Let j be a node such that

1. W_jk = -1 - δ for every k ≠ j (j receives the strongest allowed inhibition
   from every node);
2. there is a node i ≠ j with W_ij = -1 + ε for some ε ∈ (0, 1] (j inhibits i
   less than unit strength);
3. 0 < θ_j ≤ θ_k for every k.

Then x_j(t) → 0 for every initial condition in the nonnegative orthant. More
precisely, there is a constant C > 0 depending on the initial condition and
the parameters such that x_j(t) ≤ C/(1 + t) for all t ≥ 0; and if
x_i(t) < x_j(t) for all large t, then x_j decays exponentially, at rate
c = δε/(ε + 2δ) (Case 1 below).

*Theorem 2 implies Theorem 1.* In a CTLN, every off-diagonal weight lies in
{-1 + ε, -1 - δ} ⊂ [-1 - δ, 0] because 0 < ε < 1. A proper source j has no
in-edges, so W_jk = -1 - δ for all k ≠ j, and it has an out-neighbour i, for
which W_ij = -1 + ε with ε ∈ (0, 1). All inputs equal θ. ∎

Only δ > 0 and 0 < ε < 1 are used; the upper bound ε < δ/(1 + δ) of the legal
range is not needed.

## Preliminaries

The right-hand side F(x) = -x + [Wx + θ]_+ is globally Lipschitz, so there is a
unique solution on [0, ∞), and it is C¹. Write ' for d/dt.

(P1) *Positivity.* x_k' ≥ -x_k, so x_k(t) ≥ x_k(0) e^{-t} ≥ 0.

(P2) *Boundedness.* Since W ≤ 0 off the diagonal and x ≥ 0, y_k ≤ θ_k, so
x_k' ≤ θ_k - x_k and x_k(t) ≤ max(x_k(0), θ_k) for all t.

**Lemma 1 (floor on total activity).** Let T = Σ_k x_k and τ = θ_j/(1 + δ).
If T(0) < τ then T reaches τ by time 1/δ, and once T(t₀) ≥ τ we have T(t) ≥ τ
for all t ≥ t₀.

*Proof.* For every k, y_k ≥ θ_k - (1 + δ) Σ_{m ≠ k} x_m ≥ θ_j - (1 + δ)(T - x_k).
If T(t) ≤ τ, then y_k ≥ (1 + δ)x_k ≥ 0 for every k, so [y_k]_+ = y_k and

  T' = -T + Σ_k y_k ≥ nθ_j - (1 + (1 + δ)(n - 1)) T
     ≥ nθ_j - (1 + (1 + δ)(n - 1)) θ_j/(1 + δ) = θ_j δ/(1 + δ) =: κ > 0.

So while T ≤ τ, T increases at rate at least κ; starting from T(0) ≥ 0 it
reaches τ within time τ/κ = 1/δ. For invariance, suppose T(t₀) ≥ τ and
T(t₂) < τ for some t₂ > t₀. Let s = sup{t ∈ [t₀, t₂] : T(t) ≥ τ}. By
continuity T(s) = τ and T ≤ τ on [s, t₂], so T' ≥ κ > 0 there and
T(t₂) > T(s) = τ, a contradiction. ∎

From now on fix j and i as in Theorem 2 and let t₀ ≤ 1/δ be a time with
T(t) ≥ τ for all t ≥ t₀. Write

  u = x_j,  w = x_i,  S₀ = Σ_{k ∉ {i, j}} x_k,  b = θ_j - (1 + δ) S₀.

**Lemma 2 (the two inputs).** For all t:

  (a) y_j = b - (1 + δ) w exactly;
  (b) y_i ≥ b - (1 - ε) u;
  (c) for t ≥ t₀, b ≤ (1 + δ)(u + w), equivalently y_j ≤ (1 + δ) u.

*Proof.* (a) is hypothesis 1. For (b), y_i = θ_i + (-1 + ε)u +
Σ_{k ∉ {i,j}} W_ik x_k ≥ θ_j - (1 - ε)u - (1 + δ)S₀ by hypotheses 2 and 3 and
W_ik ≥ -1 - δ. For (c), T ≥ τ means (1 + δ)(u + w + S₀) ≥ θ_j. ∎

Combining (a) and (b): y_i ≥ y_j + (1 + δ) w - (1 - ε) u.  (★)

**Lemma 3 (u stays positive or stays zero).** For t ≥ t₀, u' ≤ -u + (1 + δ)u
= δu by Lemma 2(c). Hence if u(t₀) = 0 then u ≡ 0 on [t₀, ∞) (Grönwall) and
there is nothing to prove. If u(t₀) > 0 then u(t) ≥ u(t₀)e^{-(t - t₀)} > 0
for all t ≥ t₀ by (P1). Assume the latter from now on.

Let A = {t ≥ t₀ : y_j(t) ≤ 0} and B = {t ≥ t₀ : y_j(t) > 0}. Set ψ = w/u
(a C¹ function on [t₀, ∞)) and D = w - u.

**Lemma 4 (pointwise inequalities).** For t ≥ t₀:

  On A:  u' = -u,  D' ≥ -D,  ψ' ≥ 0.
  On B:  u' = -u + y_j ≤ δu,  D' ≥ δw + εu,
         ψ' ≥ δ + ε if ψ ≥ 1,  and  ψ' ≥ (1 + δ)ψ - (1 - ε) if ψ < 1.

*Proof.* On A, [y_j]_+ = 0 so u' = -u, and w' = -w + [y_i]_+ ≥ -w. Then
D' ≥ -w + u = -D and ψ' = (w'u - wu')/u² ≥ (-wu + wu)/u² = 0.

On B, u' = -u + y_j and, using w' ≥ -w + y_i and (★),
D' ≥ -w + y_j + (1 + δ)w - (1 - ε)u + u - y_j = δw + εu. Also u' ≤ δu by
Lemma 2(c). For ψ, use w' ≥ -w + y_i ≥ -w + b - (1 - ε)u (Lemma 2(b)) and
u' = -u + b - (1 + δ)w (Lemma 2(a)); since u > 0,

  w'u - wu' ≥ (-w + b - (1 - ε)u)u - w(-u + b - (1 + δ)w)
            = b(u - w) - (1 - ε)u² + (1 + δ)w².

If ψ ≥ 1, then u - w ≤ 0 and b ≤ (1 + δ)(u + w) (Lemma 2(c)), so
b(u - w) ≥ (1 + δ)(u + w)(u - w) = (1 + δ)(u² - w²), and the right side is at
least (1 + δ)u² - (1 - ε)u² = (δ + ε)u². Dividing by u² gives ψ' ≥ δ + ε.

If ψ < 1, then u - w > 0 and, on B, b = y_j + (1 + δ)w > (1 + δ)w, so
b(u - w) ≥ (1 + δ)w(u - w), and the right side is at least
(1 + δ)wu - (1 - ε)u². Dividing by u² gives ψ' ≥ (1 + δ)ψ - (1 - ε). ∎

Write ψ_c = (1 - ε)/(1 + δ) < 1. By Lemma 4, ψ' ≥ 0 at every t ≥ t₀ with
ψ(t) > ψ_c (on A always; on B because (1 + δ)ψ - (1 - ε) > 0 or ψ' ≥ δ + ε).

**Lemma 5 (ψ ≥ 1 is forward invariant).** If ψ(t₁) ≥ 1 for some t₁ ≥ t₀,
then ψ(t) ≥ 1 for all t ≥ t₁.

*Proof.* Suppose ψ(t₂) < 1 for some t₂ > t₁ and let
s = sup{t ∈ [t₁, t₂] : ψ(t) ≥ 1}; then ψ(s) = 1 and ψ < 1 on (s, t₂]. By
continuity there is s' ∈ (s, t₂] with ψ > ψ_c on [s, s'], so ψ' ≥ 0 there and
ψ(s') ≥ ψ(s) = 1, a contradiction. ∎

## Proof of Theorem 2

Exactly one of two cases holds.

**Case 1: ψ(t) < 1 (that is, w < u) for all t ≥ t₀.** Then D < 0 on
[t₀, ∞), so |D| = u - w ∈ (0, u]. Fix K = 2δ/ε and let H = u + K|D| = u - KD.
Then u ≤ H ≤ (1 + K)u.

- On A: H' = u' - KD' ≤ -u + KD = -u - K|D| = -H.
- On B: H' ≤ δu - K(δw + εu) ≤ (δ - Kε)u = -δu ≤ -δ H/(1 + K).

With c = min(1, δ/(1 + K)) = δε/(ε + 2δ) we get H' ≤ -cH on [t₀, ∞), so
u(t) ≤ H(t) ≤ H(t₀) e^{-c(t - t₀)} → 0, exponentially.

**Case 2: ψ(t₁) ≥ 1 for some t₁ ≥ t₀.** By Lemma 5, ψ ≥ 1 on [t₁, ∞). Let

  V = log u - ψ   on [t₁, ∞).

On A, V' = -1 - ψ' ≤ -1. On B, V' = u'/u - ψ' ≤ δ - (δ + ε) = -ε. With
γ = min(1, ε) = ε (recall ε ≤ 1) we get V' ≤ -γ, hence for t ≥ t₁

  log u(t) ≤ V(t₁) + ψ(t) - γ(t - t₁).                        (1)

Also ψ(t) = w(t)/u(t) and w ≤ w̄ := max(x_i(0), θ_i) by (P2), so

  log u(t) ≤ log w̄ - log ψ(t).                                (2)

For t > t₁ either ψ(t) ≤ γ(t - t₁)/2, and then (1) gives
u(t) ≤ e^{V(t₁)} e^{-γ(t - t₁)/2}; or ψ(t) > γ(t - t₁)/2, and then (2) gives
u(t) ≤ 2w̄/(γ(t - t₁)). Either way u(t) → 0, at least as fast as O(1/t).

*The constant C.* In Case 1, u(t) ≤ H(t₀)e^{-c(t - t₀)} for t ≥ t₀. In Case 2,
for t ≥ t₁ + 1 the two bounds above give
u(t) ≤ max(e^{V(t₁)} e^{-γ(t - t₁)/2}, 2w̄/(γ(t - t₁))). On the remaining
bounded interval (up to t₀ or t₁ + 1), u ≤ max(u(0), θ_j) by (P2). Each of
these is at most a constant times 1/(1 + t), so x_j(t) ≤ C/(1 + t) for all
t ≥ 0, with C depending on t₀, t₁ and hence on the initial condition.

*The exponential case.* If x_i(t) < x_j(t), that is ψ(t) < 1, for all large t,
then Case 2 cannot occur, because Lemma 5 would give ψ ≥ 1 from t₁ on. So
Case 1 holds and the decay is exponential. ∎

## Remarks

1. *What is new.* Before this proof the claim was known for directed acyclic
   graphs (Lienkaemper 2022: every trajectory of a DAG CTLN converges to a
   fixed point, and proper sources are in no fixed point support). Theorem 1
   covers every graph, including networks with limit cycles, quasiperiodic or
   chaotic attractors.
2. *Rate.* The proof gives exponential decay in Case 1 and a bound of order
   1/t in Case 2. Simulations (check.py) show fast, apparently exponential,
   decay in every network tried; whether exponential decay holds in general is
   not settled here.
3. *What the proof uses.* Only the signs and the extreme values of the weights
   into j and into i: the strongest inhibition is uniform into j, j inhibits i
   at strength below 1, and j's input θ_j is minimal. The graph structure among
   the other nodes is never used. Nodes that are merely dominated (Curto,
   Geneson, Morrison) receive weaker inhibition from some nodes, Lemma 2(a)
   and (c) fail for them, and the proof does not extend to them as written.
   Lemma 2(a) is used as an equality: in Lemma 4, u' is multiplied by w, so
   an upper bound on y_j alone would not do. Hypothesis 2, on the other hand,
   is used only through W_ij ≥ -1 + ε (Lemma 2(b)), so W_ij = -1 + ε may be
   relaxed to W_ij ≥ -1 + ε with ε ∈ (0, 1].
4. *Lemma 1* is the lower half of the total-activity bound quoted in
   Curto–Morrison (2023, eq. (6)); it is proved here to keep the argument
   self-contained.
5. *A shorter route, with no case split.* Lemma 5 and the two cases can be
   replaced by one estimate, which is the argument the Lean proof follows.
   For every t ≥ t₀ (with u > 0),

     u'(u + w) - w'u ≤ -εu².                                   (3)

   If y_j ≤ 0, then u' = -u and w' ≥ -w, so the left side is at most
   -u(u + w) + wu = -u² ≤ -εu². If y_j > 0, then u' = -u + y_j and, by (★),
   w' ≥ -w + y_i ≥ y_j + δw - (1 - ε)u, so the left side is at most
   -εu² + w(y_j - (1 + δ)u) ≤ -εu² by Lemma 2(c). Dividing (3) by u² gives
   (log u - w/u)' ≤ -ε, so log u(t) ≤ log u(t₀) - w(t₀)/u(t₀) - ε(t - t₀)
   + w(t)/u(t). Splitting on whether w(t)/u(t) ≤ ε(t - t₀)/2, exactly as in
   Case 2, gives u(t) ≤ max(u(t₀)e^{-ε(t - t₀)/2}, 2w̄/(ε(t - t₀))) for
   t > t₀, so u → 0 at least as fast as O(1/t). This route does not give the
   exponential rate of Case 1.
