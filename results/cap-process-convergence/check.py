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
It also
(3) computes, by adaptive quadrature, the energies of the band and of a disk of
    area 1/2 on the torus R^2/Z^2 with the periodized Gaussian, sigma = 0.05
    (PROOF.md Section 6), and checks E(band) - E(disk) > 1e-4; and
(4) runs the process with a Mexican-hat kernel from a disk and records that the
    disk breaks into several pieces (PROOF.md Section 7, not a claim).

Ties in the field (exact on symmetric starts) are broken by a fixed rule, the
lower flat index, after rounding the field to 1e-9 of its maximum, so the run
is the same on every machine. The gated annulus has its hole slightly off
centre, so its orbit does not depend on any tie-break rule. The exactly
symmetric ring does: the script records it, without gating on it, under nine
fixed tie-break orders, some of which split it into two equal disks too far
apart to merge on the grid (METHODS.md, grid effects).

Exit 0 if (1) to (3) hold, 1 otherwise. Writes check-output.json.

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
from scipy import integrate
from scipy.ndimage import label


def setup(N, L, sigma, kernel=None):
    h = 2 * L / N
    x = (np.arange(N) - N / 2 + 0.5) * h
    X, Y = np.meshgrid(x, x, indexing="ij")
    k = np.arange(2 * N)
    k = np.where(k < N, k, k - 2 * N) * h
    KX, KY = np.meshgrid(k, k, indexing="ij")
    R2 = KX**2 + KY**2
    g = np.exp(-R2 / (2 * sigma**2)) if kernel is None else kernel(np.sqrt(R2))
    return dict(N=N, h=h, X=X, Y=Y, G=rfft2(g) * h * h)


def conv(S, A):
    N = S["N"]
    P = np.zeros((2 * N, 2 * N))
    P[:N, :N] = A
    return irfft2(rfft2(P) * S["G"], s=(2 * N, 2 * N))[:N, :N]


TIE_REL = 1e-9  # field values this close (relative to the maximum) count as tied


def cap(S, A, K, key=None):
    """Top-K cells of g * 1_A, with ties broken by a fixed rule.

    Symmetric starts (the annulus) give many cells with exactly equal field
    values, and FFT rounding (about 1e-16, and different on different CPUs)
    used to decide which of them were kept, so the orbit changed from machine
    to machine. Here the field is rounded to a grid of TIE_REL times its
    maximum and ties are broken by `key` (default: the lower flat index wins).
    The result no longer depends on rounding noise."""
    F = conv(S, A)
    q = np.round(F.ravel() / (TIE_REL * np.abs(F).max()))
    if key is None:
        key = np.arange(F.size)
    idx = np.lexsort((key, -q))[:K]
    B = np.zeros(A.size, bool)
    B[idx] = True
    return B.reshape(A.shape), F


def orbit(S, A0, K, key=None, max_steps=400):
    """Run the cap process from A0 until it stops; return (set, steps, energies)."""
    A, _ = cap(S, A0.astype(float), K, key)  # bring the start to exactly K cells
    energies, steps = [], 0
    for steps in range(1, max_steps):
        B, F = cap(S, A.astype(float), K, key)
        energies.append(float((F * A).sum() * S["h"] ** 2))
        if (B == A).all():
            break
        A = B
    return A, steps, energies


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
    # Thin annulus of radius 6. The hole is off centre by (0.25, 0.1), so the
    # width runs from about 0.48 to 1.02 and the field has no exact ties; the
    # exactly symmetric ring is recorded separately (ANNULUS_SYMMETRIC below).
    rr = np.sqrt(X**2 + Y**2)
    out["annulus"] = (rr <= 6.75) & (np.sqrt((X - 0.25) ** 2 + (Y - 0.1) ** 2) >= 6.0)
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


def torus_energies(sigma=0.05, alpha=0.5, tol=1e-13):
    """Energies of the band of width alpha and of a disk of area alpha on
    R^2/Z^2 with g(x) = sum_k exp(-|x+k|^2/(2 sigma^2))."""
    G1 = lambda u: np.exp(-u * u / (2 * sigma**2))
    Z = np.sqrt(2 * np.pi) * sigma
    e1 = sum(integrate.quad(lambda u: G1(u + k) * (alpha - abs(u)), -alpha, alpha,
                            points=[0.0], epsabs=tol, epsrel=tol, limit=200)[0]
             for k in range(-3, 4))
    band = Z * e1
    r = np.sqrt(alpha / np.pi)

    def lens(d):
        if d >= 2 * r:
            return 0.0
        return 2 * r * r * np.arccos(d / (2 * r)) - d / 2 * np.sqrt(4 * r * r - d * d)

    own = 2 * np.pi * integrate.quad(
        lambda p: p * np.exp(-p * p / (2 * sigma**2)) * lens(p), 0, 2 * r,
        points=[10 * sigma], epsabs=tol, epsrel=tol, limit=400)[0]
    images = 0.0
    for kx in range(-2, 3):
        for ky in range(-2, 3):
            if kx == 0 and ky == 0:
                continue
            f = lambda th, p: p * lens(p) * np.exp(
                -((p * np.cos(th) + kx) ** 2 + (p * np.sin(th) + ky) ** 2) / (2 * sigma**2))
            images += integrate.dblquad(f, 0, 2 * r, 0, 2 * np.pi,
                                        epsabs=1e-15, epsrel=1e-10)[0]
    return band, own + images, 2 * np.pi * sigma**2


def main(quick):
    t0 = time.time()
    N = 256 if quick else 512
    L, sigma, R = (12.0 if quick else 20.0), 1.0, 3.0
    S = setup(N, L, sigma)
    K = int(round(np.pi * R**2 / S["h"] ** 2))
    rng = np.random.default_rng(17)
    rows, ok = [], True
    st = starts(S, R, rng)
    for name, A0 in st.items():
        A, steps, energies = orbit(S, A0, K)
        mono = bool(all(b >= a - 1e-9 * abs(a) for a, b in zip(energies, energies[1:])))
        dfc = deficit(S, A)
        good = bool(mono and dfc < 0.05)
        ok &= bool(good)
        rows.append(dict(start=name, steps=steps, energy_monotone=mono,
                         final_energy=energies[-1], final_disk_deficit=dfc,
                         passed=good))
        print(f"{name:12s} steps={steps:3d} monotone={mono} "
              f"E={energies[-1]:.3f} deficit={dfc:.4f} {'ok' if good else 'FAIL'}")
    # Observation only: the exactly symmetric ring, under the default rule and
    # eight other fixed tie-break orders. How it breaks is decided by the order;
    # some orders split it into two equal disks about 12 sigma apart, which
    # attract each other by about exp(-72) and so never move on the grid.
    rr = np.sqrt(S["X"] ** 2 + S["Y"] ** 2)
    ring = (rr >= 6.0) & (rr <= 6.75)
    sens = []
    for seed in [None] + list(range(1000, 1008)):
        key = None if seed is None else np.random.default_rng(seed).permutation(N * N)
        A, steps, _ = orbit(S, ring, K, key)
        sens.append(dict(key_seed=seed, steps=steps,
                         final_disk_deficit=deficit(S, A), pieces=int(label(A)[1])))
    n_disk = sum(r["final_disk_deficit"] < 0.05 for r in sens)
    print(f"symmetric ring under 9 tie-break orders: {n_disk} reach a disk, "
          f"{9 - n_disk} stop as far-apart pieces (observation only)")
    band, dsk, gl1 = torus_energies()
    gap = band - dsk
    band, dsk, gap = float(band), float(dsk), float(band - dsk)
    torus_ok = bool(gap > 1e-4)
    ok &= torus_ok
    print(f"torus sigma=0.05: E(band)={band:.12f} E(disk)={dsk:.12f} "
          f"gap={gap:.3e} delta={gap / (4 * gl1):.4f} {'ok' if torus_ok else 'FAIL'}")
    # Mexican hat (not radially decreasing, not positive definite): observation only
    Sm = setup(N, L, sigma, kernel=lambda r: np.exp(-r**2 / 2) - 0.6 * np.exp(-r**2 / 8))
    A, msteps, _ = orbit(Sm, disk(Sm, 0, 0, R), K)
    pieces = int(label(A)[1])
    print(f"mexican hat from a disk: stopped after {msteps} steps in {pieces} pieces")
    out = dict(mode="quick" if quick else "full", grid=N, half_width=L,
               sigma=sigma, ball_radius=R, cells=K, tie_rel=TIE_REL,
               tie_break="lower flat index", results=rows,
               symmetric_ring_tie_breaks=sens,
               torus=dict(sigma=0.05, alpha=0.5, energy_band=band, energy_disk=dsk,
                          gap=gap, g_l1=gl1, delta=gap / (4 * gl1), passed=torus_ok),
               mexican_hat_from_disk=dict(steps=msteps, pieces=pieces),
               all_passed=ok,
               python=platform.python_version(), numpy=np.__version__, scipy=__import__('scipy').__version__,
               seconds=round(time.time() - t0, 1))
    Path(__file__).with_name("check-output.json").write_text(
        json.dumps(out, indent=2) + "\n")
    print("all passed" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main("--quick" in sys.argv))
