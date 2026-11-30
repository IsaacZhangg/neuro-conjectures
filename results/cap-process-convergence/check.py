"""Work-in-progress checks for target 17 (Reid and Vempala 2022, cap process
in two or more dimensions).

The result is open; this script records the numerical evidence so far. On a
periodic-free grid in R^2 (zero padding, FFT convolution) it runs the discrete
cap process A_{t+1} = top-K cells of g * 1_{A_t} with a Gaussian kernel g, from
several starts (dust, two unequal disks, annulus, rod, crescent, square, cross,
scattered blobs), and checks that
(1) the energy E(A) = <1_A, g * 1_A> never decreases along any orbit
    (Theorem A of the planned proof), and
(2) every orbit stops at a set whose symmetric difference with the disk of the
    same area centred at its centroid is small (deficit below 0.05).

Exit 0 if both hold for every start, 1 otherwise. Writes check-output.json.

    python check.py --quick    # under a minute, 256 x 256 grid
    python check.py            # a few minutes, 512 x 512 grid
"""
from __future__ import annotations

import json
import platform
import sys
import time
from pathlib import Path

import numpy as np
from numpy.fft import irfft2, rfft2


def setup(N, L, sigma):
    h = 2 * L / N
    x = (np.arange(N) - N / 2 + 0.5) * h
    X, Y = np.meshgrid(x, x, indexing="ij")
    k = np.arange(2 * N)
    k = np.where(k < N, k, k - 2 * N) * h
    KX, KY = np.meshgrid(k, k, indexing="ij")
    g = np.exp(-(KX**2 + KY**2) / (2 * sigma**2))
    return dict(N=N, h=h, X=X, Y=Y, G=rfft2(g) * h * h)


def conv(S, A):
    N = S["N"]
    P = np.zeros((2 * N, 2 * N))
    P[:N, :N] = A
    return irfft2(rfft2(P) * S["G"], s=(2 * N, 2 * N))[:N, :N]


def cap(S, A, K):
    F = conv(S, A)
    idx = np.argpartition(F.ravel(), -K)[-K:]
    B = np.zeros(A.size, bool)
    B[idx] = True
    return B.reshape(A.shape), F


def deficit(S, A):
    X, Y, h = S["X"], S["Y"], S["h"]
    m = A.sum()
    cx, cy = (X * A).sum() / m, (Y * A).sum() / m
    r = np.sqrt(m * h * h / np.pi)
    D = (X - cx) ** 2 + (Y - cy) ** 2 <= r**2
    return float((A ^ D).sum() / m)


def disk(S, cx, cy, r):
    return (S["X"] - cx) ** 2 + (S["Y"] - cy) ** 2 <= r**2


def starts(S, R, rng):
    X, Y = S["X"], S["Y"]
    out = {}
    out["dust"] = rng.random(X.shape) < 0.5 * np.exp(-(X**2 + Y**2) / 60)
    out["two_unequal"] = disk(S, -4.5, 0, 2.4) | disk(S, 4.0, 0, 1.6)
    rr = np.sqrt(X**2 + Y**2)
    out["annulus"] = (rr >= 6.0) & (rr <= 6.0 + 0.75)
    out["rod"] = (np.abs(X) <= 9) & (np.abs(Y) <= 1.6)
    out["crescent"] = disk(S, 0, 0, 3.6) & ~disk(S, 1.6, 0, 3.0)
    out["square"] = (np.abs(X) <= 2.66) & (np.abs(Y) <= 2.66)
    out["cross"] = ((np.abs(X) <= 4.5) & (np.abs(Y) <= 1.2)) | (
        (np.abs(Y) <= 4.5) & (np.abs(X) <= 1.2))
    B = np.zeros(X.shape, bool)
    for _ in range(12):
        B |= disk(S, *rng.uniform(-6, 6, 2), 0.9)
    out["blobs"] = B
    return out


def main(quick):
    t0 = time.time()
    N = 256 if quick else 512
    L, sigma, R = (12.0 if quick else 20.0), 1.0, 3.0
    S = setup(N, L, sigma)
    K = int(round(np.pi * R**2 / S["h"] ** 2))
    rng = np.random.default_rng(17)
    rows, ok = [], True
    for name, A0 in starts(S, R, rng).items():
        # bring the start to exactly K cells with one cap step
        A, _ = cap(S, A0.astype(float), K)
        energies, steps = [], 0
        for steps in range(1, 400):
            B, F = cap(S, A.astype(float), K)
            energies.append(float((F * A).sum() * S["h"] ** 2))
            if (B == A).all():
                break
            A = B
        mono = all(b >= a - 1e-9 * abs(a) for a, b in zip(energies, energies[1:]))
        dfc = deficit(S, A)
        good = mono and dfc < 0.05
        ok &= good
        rows.append(dict(start=name, steps=steps, energy_monotone=mono,
                         final_energy=energies[-1], final_disk_deficit=dfc,
                         passed=good))
        print(f"{name:12s} steps={steps:3d} monotone={mono} "
              f"E={energies[-1]:.3f} deficit={dfc:.4f} {'ok' if good else 'FAIL'}")
    out = dict(mode="quick" if quick else "full", grid=N, half_width=L,
               sigma=sigma, ball_radius=R, cells=K, results=rows, all_passed=ok,
               python=platform.python_version(), numpy=np.__version__,
               seconds=round(time.time() - t0, 1))
    Path(__file__).with_name("check-output.json").write_text(
        json.dumps(out, indent=2) + "\n")
    print("all passed" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main("--quick" in sys.argv))
