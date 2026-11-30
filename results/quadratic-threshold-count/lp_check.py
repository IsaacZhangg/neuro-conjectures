r"""Linear-programming cross-checks of the exact counts (METHODS.md).

A sign pattern s on the cube points is a quadratic threshold function exactly
when the linear program s_i <c, phi(x_i)> >= 1 for all i is feasible (scale any
strict solution). This script
  - tests all 2^16 sign patterns for n = 4 and counts the feasible ones
    (expected T_4 = 57,574), and
  - tests 20,000 uniformly random sign patterns for n = 5 (seed 2026) and
    compares the feasible fraction with T_5 / 2^32.
It needs SciPy (HiGHS). It takes several minutes and is not part of check.py.

    python lp_check.py        writes lp-check-output.json
"""
import itertools, json, os
import numpy as np
from scipy.optimize import linprog

def features(n):
    pts = list(itertools.product([1, -1], repeat=n))
    return np.array([[1] + list(x) + [x[i]*x[j] for i in range(n) for j in range(i+1, n)]
                     for x in pts], float)

def feasible(F, s):
    r = linprog(np.zeros(F.shape[1]), A_ub=-(s[:, None]*F), b_ub=-np.ones(len(s)),
                bounds=[(None, None)]*F.shape[1], method='highs')
    return r.status == 0

def main():
    out = {}
    F = features(4); N = F.shape[0]
    cnt = sum(feasible(F, np.array([1 if mask >> i & 1 else -1 for i in range(N)]))
              for mask in range(1 << N))
    out['n4_all_patterns'] = {'feasible': int(cnt), 'expected_T4': 57574, 'pass': cnt == 57574}
    F = features(5); N = F.shape[0]; rng = np.random.default_rng(2026); K = 20000
    c = sum(feasible(F, rng.choice([-1, 1], size=N)) for _ in range(K))
    p = c / K; se = (p*(1-p)/K)**0.5; exact = 1414120376 / 2**32
    out['n5_random_patterns'] = {'samples': K, 'feasible': int(c), 'fraction': p, 'se': se,
                                 'exact_T5_over_2^32': exact, 'z': (p-exact)/se,
                                 'pass': abs(p-exact) < 4*se}
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                     'lp-check-output.json'), 'w'), indent=1)

if __name__ == '__main__':
    main()
