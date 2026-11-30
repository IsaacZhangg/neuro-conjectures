"""Placeholder check for the work-in-progress folder: the antichain property
of stable supports on random symmetric networks (several seeds)."""
import argparse, itertools, numpy as np

def stable_supports(A):
    n = A.shape[0]; out = []
    for k in range(1, n + 1):
        for s in itertools.combinations(range(n), k):
            idx = list(s); As = A[np.ix_(idx, idx)]
            if np.linalg.eigvalsh(As)[0] <= 1e-9: continue
            x = np.linalg.solve(As, np.ones(k))
            if x.min() <= 1e-9: continue
            rest = [j for j in range(n) if j not in s]
            if rest and (A[np.ix_(rest, idx)] @ x - 1).min() <= 1e-9: continue
            out.append(set(s))
    return out

def main():
    p = argparse.ArgumentParser(); p.add_argument('--quick', action='store_true'); a = p.parse_args()
    trials = 200 if a.quick else 5000
    for seed in range(3):
        rng = np.random.default_rng(seed)
        for _ in range(trials):
            n = int(rng.integers(2, 7)); M = rng.normal(size=(n, n)) * rng.uniform(0.3, 2)
            A = (M + M.T) / 2; np.fill_diagonal(A, 1.0)
            S = stable_supports(A)
            for u, v in itertools.combinations(S, 2):
                assert not (u <= v or v <= u)
    print('antichain property held on all samples')

if __name__ == '__main__':
    main()
