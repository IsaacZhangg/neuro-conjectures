# Proofs

Notation as in [CLAIM.md](CLAIM.md). Write c = η d(s) = η/|S| > 0. All
results below hold for every c > 0, not only c ≤ 1/|S|. At a state s write
πₐ = πₜ(a|s), g = gₜ(s) and k = |A(s)|. One step at s is

θ'ₐ = θₐ + c(1{a = g} − πₐ).

## Lemma 1 (the greedy action never loses probability)

π'_g ≥ π_g, with equality only if π_g = 1.

*Proof.* Put p = π_g. Then θ'_g = θ_g + c(1 − p) and θ'ₐ = θₐ − cπₐ for
a ≠ g, so

π'_g = p e^{c(1−p)} / (p e^{c(1−p)} + Σ_{a≠g} πₐ e^{−cπₐ}).

Hence π'_g ≥ p if and only if (1 − p) e^{c(1−p)} ≥ Σ_{a≠g} πₐ e^{−cπₐ}.
Each e^{−cπₐ} ≤ 1 and Σ_{a≠g} πₐ = 1 − p, so the right side is at most
1 − p, which is at most the left side, with strict inequality whenever
1 − p > 0 (then e^{c(1−p)} > 1). ∎

## Lemma 2 (an action that is greedy only finitely often vanishes)

If b is not greedy at s for any t ≥ T, then πₜ(b|s) → 0.

*Proof.* The sum Σₐ θₜ(s, a) is conserved, because the increments sum to
c(1 − Σₐ πₐ) = 0. Call its value kθ̄, so maxₐ θₜ(s, a) ≥ θ̄ for all t. For
t ≥ T, θₜ₊₁(s, b) = θₜ(s, b) − cπₜ(b|s), so θₜ(s, b) is nonincreasing.
If it is bounded below by M, then c Σ_{t≥T} πₜ(b|s) ≤ θ_T(s, b) − M < ∞,
so πₜ(b|s) → 0. Otherwise θₜ(s, b) → −∞ and
πₜ(b|s) ≤ exp(θₜ(s, b) − maxₐ θₜ(s, a)) ≤ exp(θₜ(s, b) − θ̄) → 0. ∎

## Lemma 3 (eventually constant greedy policy, and the local basin)

(a) If there is a deterministic policy g and a time T with gₜ = g at every
state for all t ≥ T, then g = a* and πₜ → π*.

(b) There is δ > 0 such that, if πₜ(a*(s)|s) ≥ 1 − δ at every state for
one t, then the same holds for all later times, gₜ = a* from then on, and
πₜ → π*, so Q^{πₜ} → Q*.

*Proof.* (a) By Lemma 2 every action other than g(s) has πₜ(·|s) → 0, so
πₜ → e_g, the deterministic policy g. Q^π is continuous in π (it is
(I − γP^π)⁻¹ applied to a reward vector, and I − γP^π is invertible for
every π). Since g(s) ∈ argmax Q^{πₜ}(s, ·) for all t ≥ T, passing to the
limit gives Q^g(s, g(s)) ≥ Q^g(s, a) for all s and a. So V^g satisfies the
Bellman optimality equation, V^g = V*, g is optimal, and by uniqueness of
the optimal action g = a*.

(b) Q* has a strict gap at every state, so by continuity there is δ > 0
such that every policy π with π(a*(s)|s) ≥ 1 − δ at all states has
argmax Q^π(s, ·) = {a*(s)} at all states. If πₜ lies in this set, then
gₜ = a*, and by Lemma 1 πₜ₊₁(a*(s)|s) ≥ πₜ(a*(s)|s), so πₜ₊₁ lies in it too.
By induction gₜ = a* forever, and (a) applies. ∎

## Theorem A (acyclic MDPs converge)

Suppose the states can be ordered so that every action at a state with
more than one action moves only to strictly later states (states with one
action are unrestricted). Then for every c > 0 and every finite θ₀,
πₜ → π* and Q^{πₜ} → Q*. There is no restriction on the number of actions.

*Proof.* Q^π(s, ·) = r(s, ·) + γ Σ_{s'} P(s'|s, ·) V^π(s'), and V^π(s') for
s' later than s depends only on the policy at s' and later states. A state
with one action has nothing to learn. Go backwards through the order.
Suppose that at every state later than s, πₜ(·|s') → π*(·|s'). Then
V^{πₜ}(s') → V*(s') for all those s' (continuity, applied to the subMDP
of later states, which is closed under transitions), hence
Q^{πₜ}(s, ·) → Q*(s, ·). Q*(s, ·) has a unique maximizer a*(s) with a
positive gap, so there is T with gₜ(s) = a*(s) for all t ≥ T. The update at
s does not change Q^{π}(s, ·), so Lemma 2 applies at s alone: every other
action has πₜ(·|s) → 0. This completes the induction. ∎

Theorem A covers finite-horizon problems written as discounted MDPs with
the time step in the state, and every state where the greedy action does
not depend on the policy (for example a one-state bandit).

## Theorem B (one decision state, any number of actions)

Suppose exactly one state s has more than one action (k ≥ 2 actions, any
transitions anywhere). Then for every c > 0 and every finite θ₀,
πₜ(a*(s)|s) → 1 and Q^{πₜ} → Q*. The proof also works for step sizes
cₜ ∈ [c_min, c_max] with c_min > 0 and for any tie-breaking rule.

*Reduction.* Let v = V^π(s). For x ≠ s let τ be the first time the chain
from x hits s (the chain does not depend on π away from s). Then
V^π(x) = A(x) + B(x) v with A(x) = E_x[Σ_{t<τ} γᵗ rₜ] and B(x) = E_x[γ^τ]
∈ [0, 1], independent of π. Hence Q^π(s, a) = kₐ + βₐ v with βₐ ∈ [0, γ]
independent of π. Put uₐ = 1 − βₐ ∈ [1 − γ, 1] and vₐ = kₐ/uₐ, the value
of always playing a at s. From v = Σₐ πₐ Q^π(s, a),

v = Σₐ wₐ vₐ,  wₐ = πₐuₐ / Σ_b π_b u_b,

so v lies in [m, v*] with m = minₐ vₐ and v* = maxₐ vₐ = V*(s), and the
unique optimal action a* is the unique maximizer of vₐ. Q^{πₜ} → Q* iff
vₜ → v*.

*The greedy action depends on v alone.* Q^π(s, a) − v = Lₐ(v) with
Lₐ(v) = kₐ − uₐ v = uₐ(vₐ − v). For an action e let
Wₑ = {v ∈ [m, v*] : Lₑ(v) = max_b L_b(v)} and σₑ = sup Wₑ. If gₜ = e then
vₜ ∈ Wₑ, so vₜ ≤ σₑ.

*Claim: for e ≠ a* with Wₑ nonempty, σₑ < v* and σₑ < vₑ.* Wₑ is closed,
so σₑ ∈ Wₑ. At v*, L_{a*}(v*) = 0 > uₑ(vₑ − v*) = Lₑ(v*), so v* ∉ Wₑ and
σₑ < v*. Then Lₑ(σₑ) = max_b L_b(σₑ) ≥ L_{a*}(σₑ) = u_{a*}(v* − σₑ) > 0,
so uₑ(vₑ − σₑ) > 0, that is vₑ > σₑ. So an action other than a* can be
greedy only at values strictly below its own deterministic value.

*Proof of the theorem.* Let E_∞ be the set of actions greedy at infinitely
many times; after some time every greedy action lies in E_∞, so by
Lemma 2 πₜ(a|s) → 0 for a ∉ E_∞. Since wₐ ≤ πₐ/(1 − γ), this gives
liminf vₜ ≥ min_{a ∈ E_∞} vₐ. Suppose E_∞ ≠ {a*}, and pick e ∈ E_∞ \ {a*}
with the smallest σₑ. Every a ∈ E_∞ has vₐ > σₑ: for a* by the claim, and
for a ≠ a* because vₐ > σₐ ≥ σₑ. So vₜ > σₑ for all large t, and e is never
greedy again, a contradiction. Hence gₜ = a* eventually, and Lemma 3(a)
(here simply: every gap θ_{a*} − θ_b grows by at least c(1 − π_{a*}))
gives πₜ(a*|s) → 1. ∎

Nothing here needs the value to rise. Numerically the approach can be very
slow near ties: a non-optimal action b with v_b just below v* stays greedy
for long phases while low-probability actions hold v below σ_b. Those
actions are greedy only finitely often, so their probability decays, but
only like 1/(ct).

## Proposition C (if Q^{πₜ} converges at all, it converges to Q*)

If Q^{πₜ} → Q̄ for some Q̄, then Q̄ = Q* and πₜ → π*.

*Proof.* Let M(s) = argmax_a Q̄(s, a). An action outside M(s) is
eventually never greedy, so by Lemma 2 every ω-limit point π̄ of πₜ is
supported on M, and Q^{π̄} = Q̄ by continuity. Then
V^{π̄}(s) = Σₐ π̄(a|s) Q̄(s, a) = maxₐ Q̄(s, a) = maxₐ [r(s, a) + γ Σ P V^{π̄}],
so V^{π̄} solves the Bellman optimality equation, V^{π̄} = V* and Q̄ = Q*.
Every action other than a*(s) is then eventually not greedy, and Lemma 3(a)
gives πₜ → π*. ∎

So the conjecture fails only if Q^{πₜ} oscillates forever.

## Theorem R (reduction to a static lemma)

Call a choice of nonempty sets E(s) ⊆ A(s) *self-consistent* if for every
state s and every e ∈ E(s) there is a policy π supported on E (it may
depend on e) with e ∈ argmax_{a ∈ A(s)} Q^π(s, a), the maximum taken over
all actions.

The set E_∞(s) of actions greedy infinitely often is self-consistent.
Hence, for any MDP in which the only self-consistent choice is
E(s) = {a*(s)}, U_CE converges from every θ₀ and for every c > 0.

*Proof.* Fix e ∈ E_∞(s) and times t_j with g_{t_j}(s) = e. A subsequence
of π_{t_j} converges to some π̄. By Lemma 2, π̄ is supported on E_∞. By
continuity, e ∈ argmax Q^{π̄}(s, ·). If E_∞ = {a*}, Lemma 3(a) finishes. ∎

The argument of Theorem B proves this static lemma whenever only one state
has |E(s)| ≥ 2, and any counterexample to the conjecture must contain a
self-consistent choice other than the optimal policy.

**The static lemma is false in general.** The 3-state, 3-action MDP in
[self_consistent_example.json](self_consistent_example.json) (γ = 0.99,
optimal policy (0, 2, 2), smallest gap in Q* about 0.12) has the
self-consistent choice E = ({0, 1, 2}, {0}, {0, 2}): each of its six
actions is greedy, with margin at least 0.12, under a policy supported on
E, and the file lists those policies. U_CE still converges there from
random starts inside E (check.py, part 3). So Theorem R alone cannot settle
the conjecture; a proof of the general case needs a stronger property of
the set of actions that stay greedy forever.

## Remark (two actions)

With two actions, U_CE moves θ_g up by c(1 − π_g) and the other logit down
by cπ_other = c(1 − π_g). With only one non-greedy action this coincides
with their modified update U_MCE (which penalizes the non-greedy actions
equally), so their Theorem 3 gives convergence. A counterexample therefore
needs a state with at least three actions.
