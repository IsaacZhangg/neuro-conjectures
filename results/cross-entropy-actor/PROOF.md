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

## Remark (two actions)

With two actions, U_CE moves θ_g up by c(1 − π_g) and the other logit down
by cπ_other = c(1 − π_g). With only one non-greedy action this coincides
with their modified update U_MCE (which penalizes the non-greedy actions
equally), so their Theorem 3 gives convergence. A counterexample therefore
needs a state with at least three actions.
