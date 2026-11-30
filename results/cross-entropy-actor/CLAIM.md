# Claim (target 29)

Setting (docs/candidates.md, target 29; Laroche & Tachet des Combes,
arXiv:2202.07496, §2.3 and §3.1). Finite discounted MDP, 0 < γ < 1, bounded
rewards, a unique optimal action at every state. Softmax policy
πₜ(a|s) = softmax(θₜ(s, ·))ₐ. The critic is exact: gₜ(s) is the first
maximizer of Q^{πₜ}(s, ·) in a fixed action order. At every state at once,

θₜ₊₁(s, a) = θₜ(s, a) + η d(s) [1{a = gₜ(s)} − πₜ(a|s)],

with d(s) = 1/|S| and a fixed η ∈ (0, 1].

Question: does ‖Q^{πₜ} − Q*‖∞ → 0 from every finite θ₀?

A single step that lowers the value (their Proposition 1) is not a
counterexample to eventual optimality.
