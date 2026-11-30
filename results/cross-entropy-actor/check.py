"""Placeholder check for the work-in-progress folder: the exact cross-entropy
actor reaches the optimal greedy policy on random small MDPs (several seeds)."""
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
    print('greedy action optimal at every state after T steps on all samples')


if __name__ == '__main__':
    main()
