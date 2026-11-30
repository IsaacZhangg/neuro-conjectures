r"""Summarize the Monte Carlo runs of mc_estimate.py (METHODS.md).

Reads the files mc_data/mc_n*_s*.json, and for each n and level k reports the
estimate of 1 - q_k with its standard error next to the generalized-3-cube
prediction E[Y_k]/8, where Y_k counts the 3-cubes avoiding e0 with exactly 7
points in a random k-subset S (PROOF.md, Section 6):

    E[Y_k] = K_n (1 - 8/N) * 8 * C(N-9, k-7) / C(N-1, k),
    K_n = 2^(n-3) (4^n - 3*3^n + 3*2^n - 1) / 6.

For the top level k = m - 1 it also prints the Theorem A interval for T_n/Q_n,
[q, 1 - (1 - rho)(1 - q)] evaluated at the estimate (an estimate, not a bound).
Writes mc_results.json.

    python mc_summary.py
"""
import glob, json, math, os
from fractions import Fraction

def K(n):
    return 2**(n-3) * (4**n - 3*3**n + 3*2**n - 1) // 6

def cube_pred(n, k):
    N = 2**n
    return float(Fraction(K(n) * (N - 8) * math.comb(N-9, k-7), N * math.comb(N-1, k)))

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    rows = []
    for f in sorted(glob.glob(os.path.join(here, 'mc_data', 'mc_n*_s*.json'))):
        d = json.load(open(f)); n, N, m = d['n'], d['N'], d['m']
        rho = (m-1)/(N-m+1)
        for k, L in sorted(d['levels'].items(), key=lambda t: -int(t[0])):
            k = int(k); one_minus_q = 1 - L['q']; pred = cube_pred(n, k)
            row = {'n': n, 'k': k, 'm': m, 'K_samples': d['K'], 'seed': d['seed'],
                   'one_minus_q': one_minus_q, 'se': L['se'], 'cube_prediction': pred,
                   'ratio_to_prediction': one_minus_q / pred, 'kinds': L['kinds'],
                   'circuit_sizes': L['circuit_sizes'],
                   'source': os.path.basename(f)}
            if k == m - 1:
                row['T_over_Q_interval'] = [L['q'], 1 - (1-rho)*(1-L['q'])]
            rows.append(row)
    rows.sort(key=lambda r: (r['n'], -r['k']))
    print(f"{'n':>3} {'k':>4} {'1-q':>10} {'se':>9} {'cube pred':>10} {'ratio':>6}  T/Q interval")
    for r in rows:
        iv = r.get('T_over_Q_interval')
        ivs = f"[{iv[0]:.4f}, {iv[1]:.4f}]" if iv else ''
        print(f"{r['n']:>3} {r['k']:>4} {r['one_minus_q']:>10.5f} {r['se']:>9.5f} "
              f"{r['cube_prediction']:>10.5f} {r['ratio_to_prediction']:>6.2f}  {ivs}")
    json.dump(rows, open(os.path.join(here, 'mc_results.json'), 'w'), indent=1)

if __name__ == '__main__':
    main()
