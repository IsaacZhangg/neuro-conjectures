"""Exact rational checks for the counterexample (no floating point)."""
from fractions import Fraction as F
from itertools import combinations, product

W = [[F(9, 10), F(-2), F(1, 10)], [F(2), F(9, 10), F(-5)], [F(-10), F(5), F(-3)]]
D = [F(51, 50), F(-7, 20), F(-1, 2)]
XSTAR = [F(1, 5), F(1, 2), F(0)]
N = 3


def det(M):
    n = len(M)
    if n == 0:
        return F(1)
    if n == 1:
        return M[0][0]
    return sum((-1) ** j * M[0][j] * det([row[:j] + row[j + 1:] for row in M[1:]]) for j in range(n))


def sub(M, S):
    return [[M[i][j] for j in S] for i in S]


def hurwitz(A):
    """Routh-Hurwitz test, exact, for n <= 3."""
    n = len(A)
    if n == 1:
        return A[0][0] < 0
    if n == 2:
        return A[0][0] + A[1][1] < 0 and det(A) > 0
    a2 = -(A[0][0] + A[1][1] + A[2][2])
    a1 = sum(det(sub(A, S)) for S in combinations(range(3), 2))
    a0 = -det(A)
    return a2 > 0 and a1 > 0 and a0 > 0 and a2 * a1 > a0


def solve(A, b):
    n = len(A)
    M = [A[i][:] + [b[i]] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [M[r][k] - f * M[c][k] for k in range(n + 1)]
    return [M[i][n] / M[i][i] for i in range(n)]


def inputs(x):
    return [sum(W[i][j] * x[j] for j in range(N)) + D[i] for i in range(N)]


def equilibria(cap):
    """All equilibria of x = clip_0^cap(Wx + d); cap=None means ReLU (no upper cap).
    Each neuron is off (x_i=0, input<=0), linear (x_i=input in [0,cap]) or saturated
    (x_i=cap, input>=cap)."""
    modes = ["off", "lin"] + ([] if cap is None else ["sat"])
    found = set()
    for pat in product(modes, repeat=N):
        L = [i for i in range(N) if pat[i] == "lin"]
        fixed = {i: (F(0) if pat[i] == "off" else cap) for i in range(N) if pat[i] != "lin"}
        if L:
            A = [[(1 if i == j else 0) - W[i][j] for j in L] for i in L]
            b = [D[i] + sum(W[i][j] * v for j, v in fixed.items()) for i in L]
            if det(A) == 0:
                return None  # degenerate, would need separate treatment
            xl = solve(A, b)
        else:
            xl = []
        x = [None] * N
        for i, v in fixed.items():
            x[i] = v
        for i, v in zip(L, xl):
            x[i] = v
        u = inputs(x)
        ok = True
        for i in range(N):
            if pat[i] == "off":
                ok &= u[i] <= 0
            elif pat[i] == "lin":
                ok &= u[i] >= 0 and (cap is None or u[i] <= cap)
            else:
                ok &= u[i] >= cap
        if ok:
            found.add(tuple(x))
    return sorted(found)


def run():
    out = {}
    MI = [[W[i][j] - (1 if i == j else 0) for j in range(N)] for i in range(N)]
    subsets = [S for k in range(1, N + 1) for S in combinations(range(N), k)]
    out["totally_hurwitz"] = all(hurwitz(sub(MI, S)) for S in subsets)
    out["principal_minors_of_I_minus_W"] = {str(S): str(-det(sub(MI, S)) if len(S) % 2 else det(sub(MI, S))) for S in subsets}
    # Assumption 1: det W != 0 and det(I - Sigma W) != 0 for every binary diagonal Sigma
    dets = {}
    for sig in product([0, 1], repeat=N):
        M = [[(1 if i == j else 0) - sig[i] * W[i][j] for j in range(N)] for i in range(N)]
        dets[str(sig)] = str(det(M))
    out["det_W"] = str(det(W))
    out["det_I_minus_Sigma_W"] = dets
    out["assumption_1"] = det(W) != 0 and all(F(v) != 0 for v in dets.values())
    # the chosen equilibrium
    u = inputs(XSTAR)
    out["x_star"] = [str(v) for v in XSTAR]
    out["inputs_at_x_star"] = [str(v) for v in u]
    out["x_star_on_neuron3_threshold"] = u[2] == 0 and XSTAR[2] == 0
    eq_relu = equilibria(None)
    eq_cap = equilibria(F(1))
    out["equilibria_relu"] = [[str(v) for v in e] for e in eq_relu]
    out["equilibria_cap1"] = [[str(v) for v in e] for e in eq_cap]
    out["unique_equilibrium_relu"] = eq_relu == [tuple(XSTAR)]
    out["unique_equilibrium_cap1"] = eq_cap == [tuple(XSTAR)]
    # local linearity ball: ||y||_inf < 1/20 keeps neurons 1, 2 strictly linear and
    # neuron 3's input strictly inside (-1, 1), and the state inside [0,1]^3
    delta = F(1, 20)
    rown = [sum(abs(v) for v in W[i]) for i in range(N)]
    out["row_l1_norms"] = [str(v) for v in rown]
    out["local_ball_ok"] = (u[0] - rown[0] * delta > 0 and u[0] + rown[0] * delta < 1 and
                            u[1] - rown[1] * delta > 0 and u[1] + rown[1] * delta < 1 and
                            rown[2] * delta < 1 and
                            all(0 <= XSTAR[i] - delta or i == 2 for i in range(N)) and
                            all(XSTAR[i] + delta <= 1 for i in range(N)))
    out["passed"] = all(out[k] for k in ["totally_hurwitz", "assumption_1", "x_star_on_neuron3_threshold",
                                          "unique_equilibrium_relu", "unique_equilibrium_cap1", "local_ball_ok"])
    return out


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=1))
