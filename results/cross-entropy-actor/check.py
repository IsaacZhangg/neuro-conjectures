"""Numerical checks for the cross-entropy actor (U_CE) with an exact critic.

Part 1: on random small MDPs (several seeds) the greedy action is optimal at
every state after T steps.
Part 2 (Theorem B in PROOF.md): MDPs with one decision state. Checks the
reduction Q(s, a) = k_a + beta_a v against exact policy evaluation, checks
sigma_e < v_e and sigma_e < v* exactly on the upper envelope of the lines
L_a(v) = k_a - u_a v, and checks that the greedy action ends at a*."""
import argparse
import numpy as np


def softmax(th):
    e = np.exp(th - th.max(-1, keepdims=True))
    return e / e.sum(-1, keepdims=True)


def evaluate(P, R, gamma, pi):
    S = P.shape[0]
    Ppi = np.einsum('sa,sat->st', pi, P)
    V = np.linalg.solve(np.eye(S) - gamma * Ppi, (pi * R).sum(-1))
    return R + gamma * P @ V


def main():
    p = argparse.ArgumentParser(); p.add_argument('--quick', action='store_true'); a = p.parse_args()
    trials, T = (20, 4000) if a.quick else (200, 20000)
    for seed in range(3):
        rng = np.random.default_rng(seed)
        for _ in range(trials):
            S, A = int(rng.integers(1, 4)), int(rng.integers(2, 5))
            P = rng.dirichlet(np.ones(S), size=(S, A)); R = rng.normal(size=(S, A)); gamma = 0.9
            V = np.zeros(S)
            for _ in range(2000):
                V = (R + gamma * P @ V).max(-1)
            astar = (R + gamma * P @ V).argmax(-1)
            th = rng.normal(size=(S, A)) * 3
            for _ in range(T):
                pi = softmax(th)
                g = evaluate(P, R, gamma, pi).argmax(-1)
                th += (1.0 / S) * (np.eye(A)[g] - pi)
            assert (evaluate(P, R, gamma, softmax(th)).argmax(-1) == astar).all()
    print('part 1: greedy action optimal at every state after T steps on all samples')
    part2(a.quick)


def sigma(k, u, lo, hi, e):
    # sup of {v in [lo, hi] : L_e(v) = max_b L_b(v)}; the set is closed and the
    # envelope is piecewise linear, so the sup is an endpoint or a crossing.
    cand = [lo, hi]
    for b in range(len(k)):
        if u[b] != u[e]:
            x = (k[e] - k[b]) / (u[e] - u[b])
            if lo <= x <= hi:
                cand.append(x)
    best = -np.inf
    for x in cand:
        L = k - u * x
        if L[e] >= L.max() - 1e-12:
            best = max(best, x)
    return best


def part2(quick):
    trials, T = (15, 6000) if quick else (100, 60000)
    for seed in range(3):
        rng = np.random.default_rng(100 + seed)
        for _ in range(trials):
            S, A = int(rng.integers(2, 5)), int(rng.integers(3, 7))
            gamma = rng.uniform(0.8, 0.97)
            # state 0 has A actions; states 1..S-1 have one action (padded copies)
            P = rng.dirichlet(np.ones(S) * 0.5, size=(S, A)); R = rng.normal(size=(S, A))
            P[1:] = P[1:, :1]; R[1:] = R[1:, :1]
            def pol(p0):
                pi = np.zeros((S, A)); pi[0] = p0; pi[1:, 0] = 1
                return pi
            # line coefficients from two policies
            vals = []
            for a in range(A):
                Q = evaluate(P, R, gamma, pol(np.eye(A)[a]))
                vals.append(Q[0, a])
            va = np.array(vals)
            Qa = evaluate(P, R, gamma, pol(np.eye(A)[0])); v0 = Qa[0, 0]
            Qb = evaluate(P, R, gamma, pol(np.eye(A)[1])); v1 = Qb[0, 1]
            beta = (Qa[0] - Qb[0]) / (v0 - v1)
            kk = Qa[0] - beta * v0; u = 1 - beta
            assert np.allclose(kk / u, va, atol=1e-8) and (beta <= gamma + 1e-9).all()
            p0 = softmax(rng.normal(size=A)); Q = evaluate(P, R, gamma, pol(p0))
            v = (p0 * Q[0]).sum()
            assert np.allclose(Q[0], kk + beta * v, atol=1e-8)
            astar = int(va.argmax())
            for e in range(A):
                if e != astar:
                    sg = sigma(kk, u, va.min(), va.max(), e)
                    assert sg < va[astar] and sg < va[e]
            th = rng.normal(size=A) * 5
            for _ in range(T):
                p = softmax(th); g = int(evaluate(P, R, gamma, pol(p))[0].argmax())
                th += (1.0 / S) * (np.eye(A)[g] - p)
            p = softmax(th); g = int(evaluate(P, R, gamma, pol(p))[0].argmax())
            assert g == astar
    print('part 2: reduction, sigma inequalities and final greedy = a* hold on all samples')


if __name__ == '__main__':
    main()
