# Claim

Source: Gripon, Heusel, Löwe & Vermet (2016), Theorem 4.3 and Remark 4.4
(arXiv:1512.08892). Target 32 in docs/candidates.md, wording unchanged:

Let c = ⌊log N⌋ and M = ⌊αN²/(log N)²⌋, natural logarithms. Choose
independent uniform c-subsets S₁, …, S_M of {1, …, N}. Set J_ij = 1 iff some
S_μ contains both i and j, including i = j. Erase ⌊ρc⌋ uniformly chosen
elements of S₁ to obtain R. Return T(R) = {i : h_i = max_k h_k}, where
h_i = Σ_{j∈R} J_ij (ties retained).

For every fixed 0 ≤ ρ < 1, with α_ρ = −log(1 − exp(−1/(1−ρ))):
is lim_{N→∞} Pr[T(R) = S₁] equal to 1 for 0 < α < α_ρ and 0 for α > α_ρ?

## Decision rule (fixed before work)

- Proved: written proof of both limits for this ensemble and decoder.
- Partial: one of the two limits, or both for a restricted range of ρ.
- Disproved: a proof that for some fixed ρ the limit differs from the stated
  value on one side of α_ρ.
