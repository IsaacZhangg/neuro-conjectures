"""Numerical checks for the proper-source theorem (Theorems 1 and 2 in PROOF.md).

The proof is analytic; this script only checks it numerically. Three parts:

1. Survey. Random CTLNs (and random TLNs meeting the hypotheses of Theorem 2)
   with a proper source, including graphs whose other nodes carry a limit
   cycle, are integrated with RK4 from random starts. Pass if the source
   activity at the end of the run is below a small threshold in every run.
2. Pointwise lemmas. Lemmas 2 and 4 are inequalities in the current state x
   alone (given total activity T >= theta_j/(1+delta)). They are evaluated at
   random states and at states visited by trajectories. Pass if no inequality
   fails beyond rounding.
3. Lemma 1. Total activity never drops below theta_j/(1+delta) once reached,
   along every trajectory of part 1.

Exit 0 if every check passes, 1 otherwise. Writes check-output.json.

Small epsilon makes decay slow (the proved rate in Case 1 is about
delta*epsilon/(epsilon+2*delta)), so runs last up to t = 1000 (quick) or 2000.

    python check.py            # full run (several minutes)
    python check.py --quick    # about 30 seconds
"""
from __future__ import annotations

import json
import platform
import sys
import time
from pathlib import Path

import numpy as np

TOL = 1e-9


def ctln_batch(A, eps, delta):
    """A[b, i, j] = 1 means edge j -> i. Returns weights W[b, i, j]."""
    W = np.where(A == 1, -1.0 + eps[:, None, None], -1.0 - delta[:, None, None])
    idx = np.arange(A.shape[1])
    W[:, idx, idx] = 0.0
    return W


def rhs(W, theta, x):
    y = np.einsum("bij,bj->bi", W, x) + theta
    return -x + np.maximum(y, 0.0), y


def random_ctlns(rng, B, n, cycle_frac=0.3):
    """Random graphs on n nodes; node 0 is a proper source with >= 1 out-edge.
    A fraction get a directed cycle 1 -> 2 -> 3 -> 1 among the other nodes
    (these often have limit cycles)."""
    A = (rng.random((B, n, n)) < 0.5).astype(int)
    idx = np.arange(n)
    A[:, idx, idx] = 0
    A[:, 0, :] = 0  # no edges into node 0
    out = rng.integers(1, n, size=B)
    A[np.arange(B), out, 0] = 1  # at least one out-edge
    cyc = rng.random(B) < cycle_frac
    for b in np.where(cyc)[0]:
        A[b, 1:, 1:] = 0
        A[b, 2, 1] = A[b, 3, 2] = A[b, 1, 3] = 1
        for k in range(1, n):
            if rng.random() < 0.5:
                A[b, k, 0] = 1
        A[b, out[b], 0] = 1
    delta = rng.choice([0.02, 0.1, 0.25, 0.5, 1.0, 3.0], size=B)
    eps = rng.uniform(0.02, 0.98, size=B) * delta / (1 + delta)
    W = ctln_batch(A, eps, delta)
    theta = np.ones((B, n))
    # pick an out-neighbour i of the source for the lemma checks
    i_nb = np.array([rng.choice(np.where(A[b, :, 0] == 1)[0]) for b in range(B)])
    return W, theta, delta, eps, i_nb, cyc


def random_tlns(rng, B, n):
    """Random TLNs meeting the hypotheses of Theorem 2 with j = 0, i = 1."""
    delta = rng.choice([0.05, 0.3, 1.0, 2.0], size=B)
    W = -rng.uniform(0, 1, size=(B, n, n)) * (1 + delta[:, None, None])
    idx = np.arange(n)
    W[:, idx, idx] = 0.0
    W[:, 0, 1:] = -1 - delta[:, None]
    eps = rng.uniform(0.02, 1.0, size=B)
    W[:, 1, 0] = -1 + eps
    theta = rng.uniform(1.0, 2.0, size=(B, n))
    theta[:, 0] = 1.0
    return W, theta, delta, eps, np.ones(B, dtype=int)


def lemma_violations(W, theta, delta, eps, i_nb, x):
    """Evaluate Lemmas 2 and 4 at states x[b] with T >= tau. Returns counts."""
    B = x.shape[0]
    f, y = rhs(W, theta, x)
    r = np.arange(B)
    thj = theta[:, 0]
    tau = thj / (1 + delta)
    T = x.sum(1)
    ok = T >= tau
    u, w = x[:, 0], x[r, i_nb]
    up, wp = f[:, 0], f[r, i_nb]
    S0 = T - u - w
    b = thj - (1 + delta) * S0
    yj, yi = y[:, 0], y[r, i_nb]
    v = {}
    v["L2a y_j = b-(1+d)w"] = np.abs(yj - (b - (1 + delta) * w)) > TOL
    v["L2b y_i >= b-(1-e)u"] = yi < b - (1 - eps) * u - TOL
    v["L2c b <= (1+d)(u+w)"] = b > (1 + delta) * (u + w) + TOL
    pos = u > 1e-6
    Aset, Bset = yj <= 0, yj > 0
    psi = np.where(pos, w / np.where(pos, u, 1), 0)
    psip = np.where(pos, (wp * u - w * up) / np.where(pos, u, 1) ** 2, 0)
    D, Dp = w - u, wp - up
    scale = 1 + np.abs(psi)
    v["L4 A: u' = -u"] = Aset & (np.abs(up + u) > TOL)
    v["L4 A: D' >= -D"] = Aset & (Dp < -D - TOL)
    v["L4 A: psi' >= 0"] = Aset & pos & (psip < -TOL * scale)
    v["L4 B: u' <= d u"] = Bset & (up > delta * u + TOL)
    v["L4 B: D' >= d w + e u"] = Bset & (Dp < delta * w + eps * u - TOL)
    v["L4 B: psi' >= d+e (psi>=1)"] = Bset & pos & (psi >= 1) & (psip < delta + eps - TOL * scale * 1e3)
    v["L4 B: psi' >= (1+d)psi-(1-e) (psi<1)"] = (
        Bset & pos & (psi < 1) & (psip < (1 + delta) * psi - (1 - eps) - TOL * 1e3)
    )
    return {k: int((m & ok).sum()) for k, m in v.items()}, int(ok.sum())


def integrate(W, theta, x0, dt, Tend, delta, record_every, lemma_args=None):
    x = x0.copy()
    steps = int(round(Tend / dt))
    B = x.shape[0]
    tau = theta[:, 0] / (1 + delta)
    reached = x.sum(1) >= tau
    floor_viol = 0
    viol_tot, nstates = {}, 0
    for s in range(steps):
        k1, _ = rhs(W, theta, x)
        k2, _ = rhs(W, theta, x + 0.5 * dt * k1)
        k3, _ = rhs(W, theta, x + 0.5 * dt * k2)
        k4, _ = rhs(W, theta, x + dt * k3)
        x = np.maximum(x + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4), 0.0)
        T = x.sum(1)
        floor_viol += int((reached & (T < tau * (1 - 1e-9))).sum())
        reached |= T >= tau
        if lemma_args is not None and s % record_every == 0:
            vv, cnt = lemma_violations(W, theta, delta, *lemma_args, x)
            nstates += cnt
            for k, c in vv.items():
                viol_tot[k] = viol_tot.get(k, 0) + c
    return x, floor_viol, viol_tot, nstates


def main() -> int:
    quick = "--quick" in sys.argv
    t0 = time.time()
    rng = np.random.default_rng(20261130)
    n_list = [4, 5, 6] if quick else [4, 5, 6, 7, 8]
    B = 60 if quick else 250
    Tend = 1000.0 if quick else 2000.0
    dt = 0.02
    thresh = 1e-6
    results = {"survey": [], "pointwise": {}, "trajectory_lemmas": {}}
    all_ok = True
    worst = 0.0
    floor_total = 0
    traj_viol, traj_states = {}, 0
    for n in n_list:
        for kind in ("ctln", "tln"):
            if kind == "ctln":
                W, theta, delta, eps, i_nb, cyc = random_ctlns(rng, B, n)
            else:
                W, theta, delta, eps, i_nb = random_tlns(rng, B, n)
                cyc = np.zeros(B, bool)
            x0 = rng.random((B, n)) * rng.choice([0.01, 1.0, 3.0], size=(B, 1))
            x0[:, 0] = rng.uniform(0.5, 2.0, size=B)  # source starts active
            x, fv, vv, ns = integrate(W, theta, x0, dt, Tend, delta, 100, (eps, i_nb))
            floor_total += fv
            traj_states += ns
            for k, c in vv.items():
                traj_viol[k] = traj_viol.get(k, 0) + c
            m = float(x[:, 0].max())
            worst = max(worst, m)
            ok = m < thresh
            all_ok &= ok
            results["survey"].append({
                "kind": kind, "n": n, "runs": B, "with_3cycle": int(cyc.sum()),
                "t_end": Tend, "max_source_activity_at_end": m, "pass": ok,
            })
    results["survey_threshold"] = thresh
    results["lemma1_floor_violations"] = floor_total
    all_ok &= floor_total == 0
    results["trajectory_lemmas"] = {"states_checked": traj_states, "violations": traj_viol}
    all_ok &= all(c == 0 for c in traj_viol.values())

    # pointwise: random states with T >= tau
    P = 20000 if quick else 200000
    pv, pstates = {}, 0
    for n in n_list:
        for kind in ("ctln", "tln"):
            if kind == "ctln":
                W, theta, delta, eps, i_nb, _ = random_ctlns(rng, P // 10, n)
            else:
                W, theta, delta, eps, i_nb = random_tlns(rng, P // 10, n)
            x = rng.random((P // 10, n)) ** 2 * rng.choice([0.3, 1.0, 3.0], size=(P // 10, 1))
            vv, cnt = lemma_violations(W, theta, delta, eps, i_nb, x)
            pstates += cnt
            for k, c in vv.items():
                pv[k] = pv.get(k, 0) + c
    results["pointwise"] = {"states_checked": pstates, "violations": pv}
    all_ok &= all(c == 0 for c in pv.values())

    results["mode"] = "quick" if quick else "full"
    results["all_pass"] = bool(all_ok)
    results["seconds"] = round(time.time() - t0, 1)
    results["python"] = platform.python_version()
    results["numpy"] = np.__version__
    Path(__file__).with_name("check-output.json").write_text(json.dumps(results, indent=2) + "\n")
    print(f"survey: worst source activity at end {worst:.3e} (threshold {thresh})")
    print(f"lemma 1 floor violations: {floor_total}")
    print(f"trajectory states checked {traj_states}, violations {sum(traj_viol.values())}")
    print(f"random states checked {pstates}, violations {sum(pv.values())}")
    print("PASS" if all_ok else "FAIL", f"({results['seconds']} s)")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
