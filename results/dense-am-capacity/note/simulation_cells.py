# Code cells run for the dynamics part of the note, in the order they were run.
# Each cell was run in one persistent Python session; later cells use files saved by earlier ones.

# %% ---- cell 1 ----
import os, sys, numpy, scipy
print("cwd:", os.getcwd())
print("CS_WORKDIR:", os.environ.get("CS_WORKDIR"))
print("python", sys.version.split()[0], "numpy", numpy.__version__, "scipy", scipy.__version__)
print("cpus:", os.cpu_count())
try:
    import mpmath; print("mpmath", mpmath.__version__)
except Exception as e:
    print("mpmath missing:", e)
print(os.listdir("."))

# %% ---- cell 2 ----
import numpy as np, math
from scipy.special import logsumexp, softmax

rng = np.random.default_rng(20261209)

def phi(alpha, lam, s):
    s = np.asarray(s, float)
    if math.isinf(lam): return np.sqrt(2*alpha*s)
    return np.where(lam*lam*s < 2*alpha, alpha/lam + lam*s/2, np.sqrt(2*alpha*s))

def analyse(N, alpha, lam, T=12, rho=0.0, chunk=1000, seed=None):
    P = int(math.floor(math.exp(alpha*N)))
    X = rng.standard_normal((P, N))
    d2 = np.einsum("ij,ij->i", X, X); s = d2/N
    K = np.empty(P); F = np.empty(P); ebar = np.empty(P); step1 = np.empty(P)
    for i in range(0, P, chunk):
        idx = np.arange(i, min(i+chunk, P))
        G = X[idx] @ X.T
        A = softmax(lam*G, axis=1)                    # weights at x = xi_mu, all patterns
        fx = A @ X
        ebar[idx] = np.einsum("ij,ij->i", fx, X[idx])/N
        step1[idx] = np.linalg.norm(fx - X[idx], axis=1)/math.sqrt(N)
        G[idx - i, idx] = -np.inf
        K[idx] = G.max(axis=1)/N
        F[idx] = logsumexp(lam*G, axis=1)/lam/N
    margin = s - F
    # dynamics from x0 = xi_mu (+ optional random perturbation of norm rho*sqrt(N))
    Y = X.copy()
    if rho > 0:
        U = rng.standard_normal((P, N)); U /= np.linalg.norm(U, axis=1, keepdims=True)
        Y = Y + rho*math.sqrt(N)*U
    for t in range(T):
        Ynew = np.empty_like(Y)
        for i in range(0, P, chunk):
            Ynew[i:i+chunk] = softmax(lam*(Y[i:i+chunk] @ X.T), axis=1) @ X
        Y = Ynew
    dist = np.linalg.norm(Y - X, axis=1)/math.sqrt(N)
    return dict(P=P, s=s, K=K, F=F, margin=margin, ebar=ebar, step1=step1, dist=dist,
                phi=phi(alpha, lam, s), X=None)

def report(N, alpha, lam, rho=0.0):
    r = analyse(N, alpha, lam, rho=rho)
    ok_s = r["margin"] > 0; ok_d = r["dist"] < 0.05
    print(f"\n=== lam={lam} N={N} alpha={alpha} P={r['P']} rho={rho}")
    print(f"static ok & dyn ok: {np.sum(ok_s & ok_d)}   static ok & dyn fail: {np.sum(ok_s & ~ok_d)}   "
          f"static fail & dyn ok: {np.sum(~ok_s & ok_d)}   static fail & dyn fail: {np.sum(~ok_s & ~ok_d)}")
    bad = ~ok_s
    if bad.any():
        s, K, ph, eb = r["s"][bad], r["K"][bad], r["phi"][bad], r["ebar"][bad]
        outl = K > np.maximum(ph, s)
        print(f"  static failures: {bad.sum()}  (competitor above signal and bulk: {outl.sum()}, bulk-dominated: {(~outl).sum()})")
        print(f"  one-step displacement |f(xi)-xi|/sqrt(N) over failures: min {r['step1'][bad].min():.3f}  median {np.median(r['step1'][bad]):.3f}")
        print(f"  Gibbs overlap xi.f(xi)/N - s over failures: min {np.min(eb - s):+.3f}  max {np.max(eb - s):+.3f}")
        if outl.any(): print(f"    competitor case: mean(ebar - K) = {np.mean(eb[outl]-K[outl]):+.4f}")
        if (~outl).any():
            pred = np.where(lam*lam*s[~outl] < 2*alpha, lam*s[~outl], np.sqrt(2*alpha*s[~outl]))
            print(f"    bulk case: mean(ebar - predicted slope) = {np.mean(eb[~outl]-pred):+.4f}  (pred = lam*s or sqrt(2 alpha s))")
    good = ok_s
    print(f"  static successes: max one-step displacement {r['step1'][good].max():.2e}; fraction with margin<0.02: {np.mean(r['margin'][good] < 0.02):.3f}")
    # mismatches detail
    mm = ok_s ^ ok_d
    if mm.any():
        j = np.where(mm)[0][:6]
        for q in j: print(f"    mismatch: margin={r['margin'][q]:+.4f} s={r['s'][q]:.3f} K={r['K'][q]:.3f} phi={r['phi'][q]:.3f} dist={r['dist'][q]:.3f}")
    return r

r1 = report(40, 0.21, 2.0)
r2 = report(50, 0.17, 0.5)
r3 = report(30, 0.30, 1.0)
r4 = report(40, 0.21, 2.0, rho=0.2)

# %% ---- cell 3 ----
import numpy as np, math, os, json, time, pathlib
from scipy.special import logsumexp, softmax

CACHE = pathlib.Path(os.environ["CS_WORKDIR"]) / ".cache"; CACHE.mkdir(exist_ok=True)
SEED = 20261209

def probe_run(N, alpha, lam, s_lo, s_hi, n_probe=400, T=15, chunk=40, rng=None):
    """P = floor(exp(alpha N)) Gaussian patterns plus n_probe probe patterns with prescribed
    squared norms N*s (uniform directions = the law of a Gaussian pattern given its norm).
    For every probe: static margin s - F/N, Gibbs overlap x.f(x)/N at x = pattern, and the
    distance from the pattern after T steps of x -> sum_k softmax(lam x.xi_k) xi_k started at the pattern."""
    P = int(math.floor(math.exp(alpha * N)))
    X = rng.standard_normal((P, N)).astype(np.float32)
    U = rng.standard_normal((n_probe, N)); U /= np.linalg.norm(U, axis=1, keepdims=True)
    s = np.linspace(s_lo, s_hi, n_probe)
    Y0 = (np.sqrt(N * s)[:, None] * U).astype(np.float32)
    XA = np.vstack([X, Y0])                       # probes are stored patterns too
    Pa = XA.shape[0]
    margin = np.empty(n_probe); K = np.empty(n_probe); ebar = np.empty(n_probe)
    step1 = np.empty(n_probe); dist = np.empty(n_probe); amu = np.empty(n_probe)
    for i in range(0, n_probe, chunk):
        idx = np.arange(i, min(i + chunk, n_probe)); self_col = P + idx
        y0 = Y0[idx]
        G = (y0 @ XA.T).astype(np.float64)
        A = softmax(lam * G, axis=1)
        amu[idx] = A[np.arange(len(idx)), self_col]
        fx = (A @ XA).astype(np.float64)
        ebar[idx] = np.einsum("ij,ij->i", fx, y0.astype(np.float64)) / N
        step1[idx] = np.linalg.norm(fx - y0, axis=1) / math.sqrt(N)
        G[np.arange(len(idx)), self_col] = -np.inf
        K[idx] = G.max(axis=1) / N
        margin[idx] = s[idx] - logsumexp(lam * G, axis=1) / lam / N
        y = fx.astype(np.float32)
        for t in range(T - 1):
            y = (softmax(lam * (y @ XA.T).astype(np.float64), axis=1) @ XA).astype(np.float32)
        dist[idx] = np.linalg.norm(y.astype(np.float64) - y0, axis=1) / math.sqrt(N)
    return dict(s=s, margin=margin, K=K, ebar=ebar, step1=step1, dist=dist, amu=amu, P=P)

settings = [  # (label, lam, alpha, s_lo, s_hi, sizes)
    ("lam2",   2.0, 0.15, 0.12, 0.75, (30, 50, 80)),
    ("lam0.5", 0.5, 0.08, 0.08, 0.70, (40, 80, 150)),
]
rng = np.random.default_rng(SEED)
out = {}; t0 = time.time()
for label, lam, alpha, s_lo, s_hi, sizes in settings:
    for N in sizes:
        reps = []
        for rep in range(10):
            reps.append(probe_run(N, alpha, lam, s_lo, s_hi, rng=rng))
        key = f"{label}_N{N}"
        out[key] = {k: np.concatenate([r[k] for r in reps]) for k in ("s", "margin", "K", "ebar", "step1", "dist", "amu")}
        out[key]["P"] = reps[0]["P"]
        m, d = out[key]["margin"], out[key]["dist"]
        ret = d < 0.05
        print(f"{key}: P={reps[0]['P']}  probes={len(m)}  static ok={np.sum(m>0)}  "
              f"dyn retrieved={ret.sum()}  static fail & dyn retrieved={np.sum((m<=0)&ret)}  "
              f"static ok & dyn lost={np.sum((m>0)&~ret)}  largest margin among lost={m[~ret].max():+.3f}  "
              f"[{time.time()-t0:.0f}s]", flush=True)
np.savez(CACHE / "probe_runs.npz", **{f"{k}__{f}": v for k, d in out.items() for f, v in d.items()})
json.dump({"seed": SEED, "settings": [[a, b, c, d, e, list(f)] for a, b, c, d, e, f in settings], "T": 15,
           "n_probe": 400, "reps": 10, "retrieved_if_dist_below": 0.05}, open(CACHE / "probe_runs_meta.json", "w"))
print("saved", CACHE / "probe_runs.npz")

# %% ---- cell 4 ----
import numpy as np, os, json, math, pathlib
CACHE = pathlib.Path(os.environ["CS_WORKDIR"]) / ".cache"
Z = np.load(CACHE / "probe_runs.npz")
meta = json.load(open(CACHE / "probe_runs_meta.json"))
print(meta)
sets = {"lam2": (2.0, 0.15, (30, 50, 80)), "lam0.5": (0.5, 0.08, (40, 80, 150))}
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d; h = z*np.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return c - h, c + h
for lab, (lam, alpha, sizes) in sets.items():
    for N in sizes:
        g = lambda f: Z[f"{lab}_N{N}__{f}"]
        m, d, s, K, eb, a = g("margin"), g("dist"), g("s"), g("K"), g("ebar"), g("amu")
        ret = d < 0.05
        # half-retrieval margin: logistic-free estimate = margin m0 minimising misclassification of ret by (m > m0)
        order = np.argsort(m); ms = m[order]; rs = ret[order]
        err = np.cumsum(rs) + (np.sum(~rs) - np.cumsum(~rs))   # threshold after i-th: retrieved below + lost above
        i = int(np.argmin(err)); m_half = ms[i]
        scale = math.log(lam*N)/(lam*N)
        # among lost-but-statically-ok probes: how far did they end from the pattern?
        lost_ok = (m > 0) & ~ret
        print(f"{lab} N={N}: margin range [{m.min():+.3f},{m.max():+.3f}]  retrieved {ret.sum()}/{len(m)}  "
              f"min margin among retrieved {m[ret].min():+.4f}  max margin among lost {m[~ret].max():+.4f}  "
              f"best-split margin {m_half:+.4f}  log(lam N)/(lam N)={scale:.4f}  "
              f"median final dist of lost&static-ok {np.median(d[lost_ok]):.3f}")
        # Gibbs overlap for statically failing probes: prediction lam*s (uncondensed bulk) or K (condensed / outlier)
        fail = m < -0.03
        unc = lam*lam*s < 2*alpha
        if fail.sum():
            if lam < 1:
                print(f"      static-fail probes (margin<-0.03): n={fail.sum()}  median ebar/s = {np.median(eb[fail]/s[fail]):.3f} (lambda = {lam}), "
                      f"share with ebar < s: {np.mean(eb[fail] < s[fail]):.3f}")
            else:
                print(f"      static-fail probes (margin<-0.03): n={fail.sum()}  median (ebar-K) = {np.median(eb[fail]-K[fail]):+.4f}, "
                      f"share with ebar > s: {np.mean(eb[fail] > s[fail]):.3f}, uncondensed share {np.mean(unc[fail]):.2f}")
        # one-step displacement of statically failing probes
        print(f"      one-step displacement |T(xi)-xi|/sqrt(N), static-fail (margin<0): min {g('step1')[m<0].min():.3f}, median {np.median(g('step1')[m<0]):.3f}")

# %% ---- cell 5 ----
import glob as _glob, os, pathlib
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
try:
    _helper_files = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-figure-style/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
    exec(pathlib.Path(max(_helper_files, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _helper_files}) == 1 else "/helpers-not-found").read_text(encoding="utf-8"))
except OSError:
    print("figure helpers not loaded")
    apply_figure_style = lambda **k: None
    set_frame = panel_letter = goodness_arrow = lambda *a, **k: None
    panel_crops = lambda *a, **k: {}
    render_check = lambda *a, **k: dict.fromkeys(("overlaps", "outside", "cut", "small", "on_data"), ())

import numpy as np, json, math
import matplotlib.pyplot as plt
from PIL import Image

apply_figure_style(sizes=(9, 8, 7))
CACHE = pathlib.Path(os.environ["CS_WORKDIR"]) / ".cache"
Z = np.load(CACHE / "probe_runs.npz")

def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d; h = z*np.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return c - h, c + h

panels = [("lam2", r"$\lambda=2$, $\alpha=0.15$", (30, 50, 80), 0.02),
          ("lam0.5", r"$\lambda=0.5$, $\alpha=0.08$", (40, 80, 150), 0.025)]
ramp = ["#84b9f3", "#338ced", "#0e3d7e"]; marks = ["o", "s", "^"]
MIN_N = 20
fig, axes = plt.subplots(1, 2, figsize=(6.5, 2.75), sharey=True)
table = []
for ax, letter, (lab, note, sizes, w) in zip(axes, "ab", panels):
    ax.axvline(0, color="0.45", lw=0.8, ls=(0, (4, 3)), zorder=1)
    for N, col, mk in zip(sizes, ramp, marks):
        m = Z[f"{lab}_N{N}__margin"]; ret = Z[f"{lab}_N{N}__dist"] < 0.05
        edges = np.arange(np.floor(m.min()/w)*w, m.max() + w, w)
        idx = np.digitize(m, edges) - 1
        xs, ps, lo, hi = [], [], [], []
        for b in range(len(edges) - 1):
            sel = idx == b; n = int(sel.sum())
            if n < MIN_N: continue
            k = int(ret[sel].sum()); l, h = wilson(k, n)
            xs.append(edges[b] + w/2); ps.append(k/n); lo.append(k/n - l); hi.append(h - k/n)
            table.append((lab, N, round(edges[b] + w/2, 4), n, k))
        ax.errorbar(xs, ps, yerr=[lo, hi], color=col, marker=mk, ms=3.2, lw=1.1, elinewidth=0.7,
                    capsize=0, label=f"$N={N}$", zorder=3)
    ax.set_xlabel(r"Static margin  $s_\mu - F^\mu_\lambda/N$")
    ax.set_xlim(-0.27 if lab == "lam0.5" else -0.17, 0.33)
    ax.set_ylim(-0.04, 1.04)
    ax.text(0.03, 0.93, note, transform=ax.transAxes, ha="left", va="top", fontsize=8)
    ax.legend(loc="lower right", handlelength=1.6, borderaxespad=0.6)
    panel_letter(ax, letter, dx=-0.10 if letter == "b" else -0.17)
axes[0].set_ylabel("Fraction of patterns retrieved")
axes[0].annotate("static\ncriterion", xy=(0, 0.55), xytext=(-0.055, 0.55), fontsize=7, color="0.35",
                 ha="right", va="center", arrowprops=dict(arrowstyle="-", color="0.55", lw=0.6))
fig.suptitle("Patterns are retrieved only above zero static margin", x=0.075, y=1.0, ha="left", fontsize=9)
fig.subplots_adjust(wspace=0.06)

# Methods:
# 1. For each load and size, 10 independent samples of P = floor(exp(alpha N)) Gaussian patterns, each with 400 extra probe patterns of prescribed squared norm (uniform directions), stored together with the others.
# 2. For every probe, the static margin is its squared norm minus the noise term F (log-sum-exp over all other patterns), divided by N.
# 3. The update x -> sum_k softmax(lambda x.xi_k) xi_k is iterated 15 times starting at the probe; the probe counts as retrieved if the end point is within 0.05 sqrt(N) of it.
# 4. Probes are grouped in margin bins (width 0.02 at lambda = 2, 0.025 at lambda = 0.5); bins with fewer than 20 probes are left out.
# 5. Points are the fraction retrieved in each bin, bars are 95% Wilson intervals, and the dashed line marks zero margin.
fig.savefig("fig_dynamics.png")

scratch = pathlib.Path(os.environ.get("CS_WORKDIR", ".")).absolute() / ".cache"
if (os.environ.get("CS_RUN_ID") in scratch.parts or os.path.exists(scratch.with_name(".claude-science") / "run_id")):
    scratch = scratch.with_name("figure_checks")
scratch.mkdir(parents=True, exist_ok=True)
final_w, min_pt = 6.5, 7
found = render_check(fig, final_width_in=final_w, min_pt=min_pt)
findings = {k: v for k, v in found.items() if v}
saved_dpi = round(Image.open("fig_dynamics.png").info.get("dpi", (0,))[0], 1) or 400
saved_w = round(Image.open("fig_dynamics.png").size[0] / saved_dpi, 2)
print(f"layout check: {saved_w} in wide (target {final_w} in);",
      f"found {findings}" if findings else "not checked" if () in found.values() else "nothing found")
for stale in (*scratch.glob("whole.png"), *scratch.glob("crop_*.png")):
    stale.unlink(missing_ok=True)
im = Image.open("fig_dynamics.png"); wpx = round(final_w * 100)
im.resize((wpx, round(im.height * wpx / im.width))).save(scratch / "whole.png")
for letter, box in panel_crops(fig, dpi=saved_dpi).items():
    Image.open("fig_dynamics.png").crop(box).save(scratch / f"crop_{letter}.png")
print(f"saved in {scratch}: whole.png", *sorted(p.name for p in scratch.glob("crop_*.png")))
plt.close(fig)
ns = [t[3] for t in table]
print("bins plotted:", len(table), " probes per bin: min", min(ns), "median", int(np.median(ns)), "max", max(ns))
print("bins with margin centre < 0 and any probe retrieved:", [t for t in table if t[2] < 0 and t[4] > 0])

# %% ---- cell 6 ----
import glob as _glob, os, pathlib
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
try:
    _helper_files = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-figure-style/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
    exec(pathlib.Path(max(_helper_files, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _helper_files}) == 1 else "/helpers-not-found").read_text(encoding="utf-8"))
except OSError:
    print("figure helpers not loaded")
    apply_figure_style = lambda **k: None
    set_frame = panel_letter = goodness_arrow = lambda *a, **k: None
    panel_crops = lambda *a, **k: {}
    render_check = lambda *a, **k: dict.fromkeys(("overlaps", "outside", "cut", "small", "on_data"), ())

import numpy as np, json, math
import matplotlib.pyplot as plt
from PIL import Image
plt.close("all")

apply_figure_style(sizes=(9, 8, 7))
CACHE = pathlib.Path(os.environ["CS_WORKDIR"]) / ".cache"
Z = np.load(CACHE / "probe_runs.npz")

def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d; h = z*np.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return c - h, c + h

panels = [("lam2", r"$\lambda=2$, $\alpha=0.15$", (30, 50, 80), 0.02),
          ("lam0.5", r"$\lambda=0.5$, $\alpha=0.08$", (40, 80, 150), 0.025)]
ramp = ["#84b9f3", "#338ced", "#0e3d7e"]; marks = ["o", "s", "^"]
MIN_N = 20
fig, axes = plt.subplots(1, 2, figsize=(6.5, 2.75), sharey=True)
table = []
try:
    for ax, letter, (lab, note, sizes, w) in zip(axes, "ab", panels):
        ax.axvline(0, color="0.45", lw=0.8, ls=(0, (4, 3)), zorder=1)
        for N, col, mk in zip(sizes, ramp, marks):
            m = Z[f"{lab}_N{N}__margin"]; ret = Z[f"{lab}_N{N}__dist"] < 0.05
            edges = np.arange(np.floor(m.min()/w)*w, m.max() + w, w)
            idx = np.digitize(m, edges) - 1
            xs, ps, lo, hi = [], [], [], []
            for b in range(len(edges) - 1):
                sel = idx == b; n = int(sel.sum())
                if n < MIN_N: continue
                k = int(ret[sel].sum()); l, h = wilson(k, n)
                xs.append(edges[b] + w/2); ps.append(k/n); lo.append(max(k/n - l, 0.0)); hi.append(max(h - k/n, 0.0))
                table.append((lab, N, round(float(edges[b] + w/2), 4), n, k))
            ax.errorbar(xs, ps, yerr=[lo, hi], color=col, marker=mk, ms=3.2, lw=1.1, elinewidth=0.7,
                        capsize=0, label=f"$N={N}$", zorder=3)
        ax.set_xlabel(r"Static margin  $s_\mu - F^\mu_\lambda/N$")
        ax.set_xlim(-0.27 if lab == "lam0.5" else -0.17, 0.33)
        ax.set_ylim(-0.04, 1.04)
        ax.text(0.03, 0.93, note, transform=ax.transAxes, ha="left", va="top", fontsize=8)
        ax.legend(loc="lower right", handlelength=1.6, borderaxespad=0.6)
        panel_letter(ax, letter, dx=-0.10 if letter == "b" else -0.17)
    axes[0].set_ylabel("Fraction of patterns retrieved")
    axes[0].annotate("static\ncriterion", xy=(0, 0.55), xytext=(-0.055, 0.55), fontsize=7, color="0.35",
                     ha="right", va="center", arrowprops=dict(arrowstyle="-", color="0.55", lw=0.6))
    fig.suptitle("Patterns are retrieved only above zero static margin", x=0.075, y=1.0, ha="left", fontsize=9)
    fig.subplots_adjust(wspace=0.06)

    # Methods:
    # 1. For each load and size, 10 independent samples of P = floor(exp(alpha N)) Gaussian patterns, each with 400 extra probe patterns of prescribed squared norm (uniform directions), stored together with the others.
    # 2. For every probe, the static margin is its squared norm minus the noise term F (log-sum-exp over all other patterns), divided by N.
    # 3. The update x -> sum_k softmax(lambda x.xi_k) xi_k is iterated 15 times starting at the probe; the probe counts as retrieved if the end point is within 0.05 sqrt(N) of it.
    # 4. Probes are grouped in margin bins (width 0.02 at lambda = 2, 0.025 at lambda = 0.5); bins with fewer than 20 probes are left out.
    # 5. Points are the fraction retrieved in each bin, bars are 95% Wilson intervals, and the dashed line marks zero margin.
    fig.savefig("fig_dynamics.png")

    scratch = pathlib.Path(os.environ.get("CS_WORKDIR", ".")).absolute() / ".cache"
    if (os.environ.get("CS_RUN_ID") in scratch.parts or os.path.exists(scratch.with_name(".claude-science") / "run_id")):
        scratch = scratch.with_name("figure_checks")
    scratch.mkdir(parents=True, exist_ok=True)
    final_w, min_pt = 6.5, 7
    found = render_check(fig, final_width_in=final_w, min_pt=min_pt)
    findings = {k: v for k, v in found.items() if v}
    saved_dpi = round(Image.open("fig_dynamics.png").info.get("dpi", (0,))[0], 1) or 400
    saved_w = round(Image.open("fig_dynamics.png").size[0] / saved_dpi, 2)
    print(f"layout check: {saved_w} in wide (target {final_w} in);",
          f"found {findings}" if findings else "not checked" if () in found.values() else "nothing found")
    for stale in (*scratch.glob("whole.png"), *scratch.glob("crop_*.png")):
        stale.unlink(missing_ok=True)
    im = Image.open("fig_dynamics.png"); wpx = round(final_w * 100)
    im.resize((wpx, round(im.height * wpx / im.width))).save(scratch / "whole.png")
    for letter, box in panel_crops(fig, dpi=saved_dpi).items():
        Image.open("fig_dynamics.png").crop(box).save(scratch / f"crop_{letter}.png")
    print(f"saved in {scratch}: whole.png", *sorted(p.name for p in scratch.glob("crop_*.png")))
finally:
    plt.close(fig)
ns = [t[3] for t in table]
print("bins plotted:", len(table), " probes per bin: min", min(ns), "median", int(np.median(ns)), "max", max(ns))
print("bins with margin centre < 0 and any probe retrieved:", [t for t in table if t[2] < 0 and t[4] > 0])
print("bins with centre in (0, 0.03):", [t for t in table if 0 < t[2] < 0.03])

# %% ---- cell 7 ----
import glob as _glob, os, pathlib
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
try:
    _helper_files = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-figure-style/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
    exec(pathlib.Path(max(_helper_files, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _helper_files}) == 1 else "/helpers-not-found").read_text(encoding="utf-8"))
except OSError:
    print("figure helpers not loaded")
    apply_figure_style = lambda **k: None
    set_frame = panel_letter = goodness_arrow = lambda *a, **k: None
    panel_crops = lambda *a, **k: {}
    render_check = lambda *a, **k: dict.fromkeys(("overlaps", "outside", "cut", "small", "on_data"), ())

import numpy as np, json, math
import matplotlib.pyplot as plt
from PIL import Image
plt.close("all")

apply_figure_style(sizes=(9, 8, 7))
CACHE = pathlib.Path(os.environ["CS_WORKDIR"]) / ".cache"
Z = np.load(CACHE / "probe_runs.npz")

def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d; h = z*np.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return c - h, c + h

panels = [("lam2", r"$\lambda=2$, $\alpha=0.15$", (30, 50, 80), 0.02),
          ("lam0.5", r"$\lambda=0.5$, $\alpha=0.08$", (40, 80, 150), 0.025)]
ramp = ["#84b9f3", "#338ced", "#0e3d7e"]; marks = ["o", "s", "^"]
MIN_N = 20
fig, axes = plt.subplots(1, 2, figsize=(7.45, 3.0), sharey=True, sharex=True)
table = []
try:
    for ax, letter, (lab, note, sizes, w) in zip(axes, "ab", panels):
        ax.axvline(0, color="0.45", lw=0.8, ls=(0, (4, 3)), zorder=1)
        for N, col, mk in zip(sizes, ramp, marks):
            m = Z[f"{lab}_N{N}__margin"]; ret = Z[f"{lab}_N{N}__dist"] < 0.05
            edges = np.arange(np.floor(m.min()/w)*w, m.max() + w, w)
            idx = np.digitize(m, edges) - 1
            xs, ps, lo, hi = [], [], [], []
            for b in range(len(edges) - 1):
                sel = idx == b; n = int(sel.sum())
                if n < MIN_N: continue
                k = int(ret[sel].sum()); l, h = wilson(k, n)
                xs.append(edges[b] + w/2); ps.append(k/n); lo.append(max(k/n - l, 0.0)); hi.append(max(h - k/n, 0.0))
                table.append((lab, N, round(float(edges[b] + w/2), 4), n, k))
            ax.errorbar(xs, ps, yerr=[lo, hi], color=col, marker=mk, ms=3.2, lw=1.1, elinewidth=0.7,
                        capsize=0, label=f"$N={N}$", zorder=3)
        ax.set_xlabel(r"Static margin  $s_\mu - F^\mu_\lambda/N$")
        ax.set_xlim(-0.27, 0.47)
        ax.set_ylim(-0.05, 1.05)
        ax.text(0.03, 0.90, note, transform=ax.transAxes, ha="left", va="top", fontsize=8)
        ax.legend(loc="lower right", handlelength=1.6, borderaxespad=0.8)
        panel_letter(ax, letter, dx=-0.08 if letter == "b" else -0.17)
    axes[0].set_ylabel("Fraction of patterns retrieved")
    axes[0].annotate("static\ncriterion", xy=(0, 0.55), xytext=(-0.06, 0.55), fontsize=7, color="0.35",
                     ha="right", va="center", arrowprops=dict(arrowstyle="-", color="0.55", lw=0.6))
    fig.suptitle("Patterns are retrieved only above zero static margin", x=0.075, y=1.0, ha="left", fontsize=9)
    fig.subplots_adjust(wspace=0.06)

    # Methods:
    # 1. For each load and size, 10 independent samples of P = floor(exp(alpha N)) Gaussian patterns, each with 400 extra probe patterns of prescribed squared norm (uniform directions), stored together with the others.
    # 2. For every probe, the static margin is its squared norm minus the noise term F (log-sum-exp over all other patterns), divided by N.
    # 3. The update x -> sum_k softmax(lambda x.xi_k) xi_k is iterated 15 times starting at the probe; the probe counts as retrieved if the end point is within 0.05 sqrt(N) of it.
    # 4. Probes are grouped in margin bins (width 0.02 at lambda = 2, 0.025 at lambda = 0.5); bins with fewer than 20 probes are left out.
    # 5. Points are the fraction retrieved in each bin, bars are 95% Wilson intervals, and the dashed line marks zero margin.
    fig.savefig("fig_dynamics.png")

    scratch = pathlib.Path(os.environ.get("CS_WORKDIR", ".")).absolute() / ".cache"
    if (os.environ.get("CS_RUN_ID") in scratch.parts or os.path.exists(scratch.with_name(".claude-science") / "run_id")):
        scratch = scratch.with_name("figure_checks")
    scratch.mkdir(parents=True, exist_ok=True)
    final_w, min_pt = 6.5, 7
    found = render_check(fig, final_width_in=final_w, min_pt=min_pt)
    findings = {k: v for k, v in found.items() if v}
    saved_dpi = round(Image.open("fig_dynamics.png").info.get("dpi", (0,))[0], 1) or 400
    saved_w = round(Image.open("fig_dynamics.png").size[0] / saved_dpi, 2)
    print(f"layout check: {saved_w} in wide (target {final_w} in);",
          f"found {findings}" if findings else "not checked" if () in found.values() else "nothing found")
    for stale in (*scratch.glob("whole.png"), *scratch.glob("crop_*.png")):
        stale.unlink(missing_ok=True)
    im = Image.open("fig_dynamics.png"); wpx = round(final_w * 100)
    im.resize((wpx, round(im.height * wpx / im.width))).save(scratch / "whole.png")
    for letter, box in panel_crops(fig, dpi=saved_dpi).items():
        Image.open("fig_dynamics.png").crop(box).save(scratch / f"crop_{letter}.png")
    print(f"saved in {scratch}: whole.png", *sorted(p.name for p in scratch.glob("crop_*.png")))
finally:
    plt.close(fig)
ns = [t[3] for t in table]
print("bins plotted:", len(table), " probes per bin: min", min(ns), "median", int(np.median(ns)), "max", max(ns))
print("x range of plotted bin centres:", min(t[2] for t in table), max(t[2] for t in table))

# %% ---- cell 8 ----
import numpy as np, math, os, json, pathlib
from scipy.special import logsumexp, softmax
CACHE = pathlib.Path(os.environ["CS_WORKDIR"]) / ".cache"; CACHE.mkdir(exist_ok=True)

def ensemble_run(N, alpha, lam, T=15, chunk=500, rng=None):
    """All P = floor(exp(alpha N)) Gaussian patterns: static margin s - F/N and distance from the pattern after T
    steps of x -> sum_k softmax(lam x.xi_k) xi_k started at the pattern (units of sqrt N)."""
    P = int(math.floor(math.exp(alpha * N)))
    X = rng.standard_normal((P, N))
    s = (X**2).sum(1) / N
    margin = np.empty(P); dist = np.empty(P); step1 = np.empty(P)
    for i in range(0, P, chunk):
        idx = np.arange(i, min(i + chunk, P))
        G = X[idx] @ X.T
        y = softmax(lam * G, axis=1) @ X
        step1[idx] = np.linalg.norm(y - X[idx], axis=1) / math.sqrt(N)
        G[np.arange(len(idx)), idx] = -np.inf
        margin[idx] = s[idx] - logsumexp(lam * G, axis=1) / lam / N
        for t in range(T - 1):
            y = softmax(lam * (y @ X.T), axis=1) @ X
        dist[idx] = np.linalg.norm(y - X[idx], axis=1) / math.sqrt(N)
    return P, margin, dist, step1

rng = np.random.default_rng(20261210)
rows = []
for lam, N, alpha in [(2.0, 40, 0.21), (0.5, 50, 0.17), (1.0, 30, 0.30)]:
    tot = dict(P=0, ok_ret=0, ok_lost=0, fail_ret=0, fail_lost=0); mx_lost = -9; mn_step_fail = 9
    for rep in range(5):
        P, m, d, st = ensemble_run(N, alpha, lam, rng=rng)
        ret = d < 0.05
        tot["P"] += P; tot["ok_ret"] += int(np.sum((m > 0) & ret)); tot["ok_lost"] += int(np.sum((m > 0) & ~ret))
        tot["fail_ret"] += int(np.sum((m <= 0) & ret)); tot["fail_lost"] += int(np.sum((m <= 0) & ~ret))
        if (~ret).any(): mx_lost = max(mx_lost, float(m[~ret].max()))
        if (m <= 0).any(): mn_step_fail = min(mn_step_fail, float(st[m <= 0].min()))
    rows.append(dict(lam=lam, N=N, alpha=alpha, patterns_per_sample=P, **tot, largest_margin_not_retrieved=round(mx_lost, 4),
                     smallest_one_step_move_of_failing=round(mn_step_fail, 4), scale=round(math.log(lam*N)/(lam*N), 4)))
    print(rows[-1], flush=True)
json.dump(rows, open(CACHE / "ensemble_check.json", "w"), indent=1)

# %% ---- cell 9 ----
import glob as _glob, os, pathlib
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
try:
    _helper_files = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-figure-style/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
    exec(pathlib.Path(max(_helper_files, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _helper_files}) == 1 else "/helpers-not-found").read_text(encoding="utf-8"))
except OSError:
    print("figure helpers not loaded")
    apply_figure_style = lambda **k: None
    set_frame = panel_letter = goodness_arrow = lambda *a, **k: None
    panel_crops = lambda *a, **k: {}
    render_check = lambda *a, **k: dict.fromkeys(("overlaps", "outside", "cut", "small", "on_data"), ())

import json, math
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
from scipy import stats, integrate
from scipy.special import lambertw
plt.close("all")
apply_figure_style(sizes=(9, 8, 7))

res = json.load(open("sim.json"))
AB = math.log(2) / 4
lam = 0.3; c = lam * (1 - lam / 2); a = (1 - lam) ** 2
AA = float(-c * lambertw(-a / math.e, 0).real / a)
print("alpha_a(0.3) =", round(AA, 5), " (log 2)/4 =", round(AB, 5))
print("samples per point:", {k: sorted({r["trials"] for rows in res[k].values() for r in rows}) for k in ("inf", "0.3")},
      " largest P:", max(r["P"] for k in ("inf", "0.3") for rows in res[k].values() for r in rows))

def EZ(N, P):
    # expected number of ordered pairs (mu, nu) with xi_mu . xi_nu >= |xi_mu|^2, by one-dimensional quadrature
    p, _ = integrate.quad(lambda x: stats.norm.sf(np.sqrt(x)) * stats.chi2.pdf(x, N), 0, np.inf, limit=300)
    return P * (P - 1) * p

RAMP4 = ["#84b9f3", "#338ced", "#1b64be", "#0e3d7e"]; RAMP3 = ["#84b9f3", "#338ced", "#0e3d7e"]
MARK = ["o", "s", "^", "D"]
fig, axes = plt.subplots(1, 2, figsize=(7.45, 3.0), sharey=True)
try:
    def points(ax, rows, color, marker, label):
        x = np.array([r["alpha"] for r in rows]); y = np.array([r["ok"] / r["trials"] for r in rows])
        lo = np.array([r["wilson95"][0] for r in rows]); hi = np.array([r["wilson95"][1] for r in rows])
        ax.errorbar(x, y, yerr=[np.clip(y - lo, 0, None), np.clip(hi - y, 0, None)], fmt="none", ecolor=color,
                    elinewidth=0.7, zorder=3)
        ax.plot(x, y, ls="none", marker=marker, ms=3.6, color=color, label=label, zorder=4)
        return x, y
    def vline(ax, x, label, ha, y):
        ax.axvline(x, color="0.45", lw=0.8, ls=(0, (4, 3)), zorder=1)
        ax.text(x + (0.003 if ha == "left" else -0.003), y, label, fontsize=7, color="0.25", ha=ha, va="center", linespacing=1.3)

    ax = axes[0]
    for (N, rows), col, mk in zip(res["inf"].items(), RAMP4, MARK):
        N = int(N); points(ax, rows, col, mk, f"$N={N}$")
        aa = np.linspace(0.08, min(0.30, math.log(20000) / N), 120)
        ax.plot(aa, [math.exp(-EZ(N, math.floor(math.exp(t * N)))) for t in aa], color=col, lw=1.1, zorder=2)
    vline(ax, AB, "$(\\log 2)/4$\n$\\approx 0.173$", "right", 0.50)
    ax.set_xlim(0.072, 0.308)
    h, l = ax.get_legend_handles_labels()
    h.append(plt.Line2D([], [], color="0.35", lw=1.1)); l.append(r"$\exp(-\mathrm{E}\,Z_N)$")
    ax.legend(h, l, loc="lower left", handlelength=1.4, borderaxespad=0.6)
    ax.text(0.97, 0.90, r"$\lambda=\infty$", transform=ax.transAxes, ha="right", va="top", fontsize=8)
    ax.set_ylabel("P(every pattern passes\nthe static criterion)")
    panel_letter(ax, "a", dx=-0.19)

    ax = axes[1]
    for (N, rows), col, mk in zip(res["0.3"].items(), RAMP3, MARK):
        x, y = points(ax, rows, col, mk, f"$N={N}$")
        ax.plot(x, y, color=col, lw=1.1, zorder=2)
    vline(ax, AA, "$\\alpha_a(0.3)$\n$\\approx 0.118$", "right", 0.50)
    vline(ax, AB, "$(\\log 2)/4$\n$\\approx 0.173$", "left", 0.50)
    ax.set_xlim(0.052, 0.208)
    ax.legend(loc="lower left", handlelength=1.4, borderaxespad=0.6)
    ax.text(0.97, 0.90, r"$\lambda=0.3$", transform=ax.transAxes, ha="right", va="top", fontsize=8)
    panel_letter(ax, "b", dx=-0.08)
    for ax in axes:
        ax.set_ylim(-0.05, 1.05); ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
        ax.set_xlabel(r"Load  $\alpha=(\log P)/N$")
    fig.suptitle("The all-pattern transition moves toward the predicted threshold as $N$ grows", x=0.075, y=1.0, ha="left", fontsize=9)
    fig.subplots_adjust(wspace=0.06)

    # Methods:
    # 1. Read the saved Monte Carlo counts: for each size N and load, the number of samples in which every one of the P = floor(exp(alpha N)) Gaussian patterns satisfies the static criterion.
    # 2. Points are the fraction of such samples; bars are the 95% Wilson intervals stored with the counts.
    # 3. Left panel (lambda = infinity): curves are exp(-E Z_N), with E Z_N the expected number of ordered pairs in which one pattern's overlap with another is at least its squared norm, computed by one-dimensional quadrature; nothing is fitted.
    # 4. Right panel (lambda = 0.3): lines join the estimates.
    # 5. Dashed lines are the thresholds (log 2)/4 and alpha_a(0.3) from the Lambert-W formula.
    fig.savefig("fig_static.png")

    scratch = pathlib.Path(os.environ.get("CS_WORKDIR", ".")).absolute() / ".cache"
    if (os.environ.get("CS_RUN_ID") in scratch.parts or os.path.exists(scratch.with_name(".claude-science") / "run_id")):
        scratch = scratch.with_name("figure_checks")
    scratch.mkdir(parents=True, exist_ok=True)
    final_w, min_pt = 6.5, 7
    found = render_check(fig, final_width_in=final_w, min_pt=min_pt)
    findings = {k: v for k, v in found.items() if v}
    saved_dpi = round(Image.open("fig_static.png").info.get("dpi", (0,))[0], 1) or 400
    saved_w = round(Image.open("fig_static.png").size[0] / saved_dpi, 2)
    print(f"layout check: {saved_w} in wide (target {final_w} in);",
          f"found {findings}" if findings else "not checked" if () in found.values() else "nothing found")
    for stale in (*scratch.glob("whole.png"), *scratch.glob("crop_*.png")):
        stale.unlink(missing_ok=True)
    im = Image.open("fig_static.png"); wpx = round(final_w * 100)
    im.resize((wpx, round(im.height * wpx / im.width))).save(scratch / "whole.png")
    for letter, box in panel_crops(fig, dpi=saved_dpi).items():
        Image.open("fig_static.png").crop(box).save(scratch / f"crop_{letter}.png")
    print(f"saved in {scratch}: whole.png", *sorted(p.name for p in scratch.glob("crop_*.png")))
finally:
    plt.close(fig)

# %% ---- cell 10 ----
import numpy as np, math
from scipy.special import lambertw, logsumexp, softmax
from scipy.optimize import minimize_scalar
rng = np.random.default_rng(7)

def phi(alpha, lam, s):
    if math.isinf(lam): return math.sqrt(2*alpha*s)
    return alpha/lam + lam*s/2 if lam*lam*s < 2*alpha else math.sqrt(2*alpha*s)
I = lambda s: 0.5*(s - 1 - math.log(s))
J = lambda t: I(t) if t < 1 else 0.0
def s0(alpha, lam): return alpha/(lam*(1-lam/2)) if lam < 1 else 2*alpha
def alpha_a(lam):
    if lam >= 1: return 1/(2*math.e)
    a = (1-lam)**2; c = lam*(1-lam/2); return float(-c*lambertw(-a/math.e, 0).real/a)
def h(r):
    f = lambda q: -(0.5*math.log(1-q*q) - r/(1+q))
    return -minimize_scalar(f, bounds=(-0.999999, 0.999999), method="bounded", options={"xatol": 1e-12}).fun
AB = math.log(2)/4
bad = {}
def flag(name, cond, info=None):
    if not cond: bad.setdefault(name, []).append(info)

n = 200000
for _ in range(n):
    alpha = math.exp(rng.uniform(math.log(0.01), math.log(3))); s = math.exp(rng.uniform(math.log(0.02), math.log(6)))
    lam = math.exp(rng.uniform(math.log(0.05), math.log(8))); lam2 = lam*rng.uniform(0.3, 0.999)
    # Lemma phi (d): 0 <= phi_{b'} - phi_b <= alpha (1/b' - 1/b) for b' < b
    d = phi(alpha, lam2, s) - phi(alpha, lam, s)
    flag("phi_d", -1e-12 <= d <= alpha*(1/lam2 - 1/lam) + 1e-12, (alpha, s, lam, lam2))
    # Lemma phi (e): convexity of b*phi_b and derivative min(b s, sqrt(2 alpha s))
    b = lambda be: be*phi(alpha, be, s)
    eps = 1e-6*lam
    der = (b(lam+eps) - b(lam-eps))/(2*eps)
    flag("phi_e_der", abs(der - min(lam*s, math.sqrt(2*alpha*s))) < 1e-4*(1+der), (alpha, s, lam))
    flag("phi_e_chord", b(lam) - b(lam2) >= (lam-lam2)*min(lam2*s, math.sqrt(2*alpha*s)) - 1e-10, (alpha, s, lam, lam2))
    # Lemma phi (c): sign of phi(s) - s relative to s0
    flag("phi_c", (phi(alpha, lam, s) > s) == (s < s0(alpha, lam)) or abs(s - s0(alpha, lam)) < 1e-9, (alpha, s, lam))
    gamma = rng.uniform(0.001, 0.5); sigma = rng.uniform(0.01, min(s, 0.5)); K = rng.uniform(-0.5, 3*s + 1)
    # case (O), finite lambda: K >= max(s, phi) + gamma  =>  phi_{lam''}(s) <= K
    if K >= max(s, phi(alpha, lam, s)) + gamma:
        l2 = lam - min(lam/2, gamma*lam*lam/(8*alpha))
        flag("O_step", phi(alpha, l2, s) <= phi(alpha, lam, s) + gamma/4 + 1e-12 and phi(alpha, l2, s) <= K, (alpha, s, lam, gamma, K))
    # case (B): lam < 1, phi >= max(s, K) + gamma
    if lam < 1 and phi(alpha, lam, s) >= max(s, K) + gamma:
        l1 = lam + min((1-lam)/2, math.sqrt(lam*(2-lam)) - lam, gamma*lam*lam/(2*alpha))
        ok = (l1 > lam) and (l1*l1*s <= 2*alpha + 1e-12) and (phi(alpha, l1, s) >= max(s, K) - 1e-12) \
             and abs(l1*phi(alpha, l1, s) - (alpha + l1*l1*s/2)) < 1e-9 and abs(lam*phi(alpha, lam, s) - (alpha + lam*lam*s/2)) < 1e-9 \
             and (l1 + lam)/2 <= 1 - 0.75*(1-lam) + 1e-12
        flag("B_step", ok, (alpha, s, lam, gamma, K))
    # case (F): 1 < lam, D = max(phi, K) >= s + gamma  =>  lam D - lam'' max(s, D'') >= (lam - lam'')(s + c1)
    if lam > 1 and s >= sigma and max(phi(alpha, lam, s), K) >= s + gamma:
        l2 = (1+lam)/2; D = max(phi(alpha, lam, s), K); D2 = max(phi(alpha, l2, s), K)
        c1 = min(gamma/2, (l2-1)*sigma)
        flag("F_claim", lam*D - l2*max(s, D2) >= (lam-l2)*(s+c1) - 1e-10, (alpha, s, lam, gamma, K, sigma))
print("grid tests run:", n, " violations:", {k: len(v) for k, v in bad.items()} or "none")
for k, v in bad.items(): print(k, v[:3])

# conditions (C1)-(C3)
v = []
for alpha in np.linspace(AB + 1e-6, 5, 4000):
    r = 0.5
    if not (I(r) < alpha and I(r) + r/2 < 2*alpha and r + h(r) < alpha): v.append(("half", alpha))
for alpha in np.linspace(1/(2*math.e) + 1e-6, 5, 4000):
    r = 2*alpha
    if not (I(r) < alpha and I(r) + r/2 < 2*alpha and r + h(r) < alpha): v.append(("2alpha", alpha))
print("h(1/2) =", round(h(0.5), 7), " 1/2 + h(1/2) =", round(0.5 + h(0.5), 7), " bound -3/8 holds:", h(0.5) <= -0.375)
print("(C1)-(C3) violations at r0 = 1/2 (alpha > alpha_b) and r0 = 2 alpha (alpha > 1/(2e)):", v or "none")
# case B of the dynamics theorem: lam < 1, alpha_b < alpha <= alpha_a  =>  s0 < 1/2
v = []
for lam in np.linspace(0.701, 0.9999, 600):
    aa = alpha_a(lam)
    for alpha in np.linspace(AB + 1e-9, aa, 50):
        if alpha <= aa and not s0(alpha, lam) < 0.5: v.append((lam, alpha))
print("s0 < 1/2 whenever lam < 1 and alpha_b < alpha <= alpha_a: violations", v or "none")

# deterministic bounds on one sample (Proposition 'margin implies retrieval' and its lemma)
N, alpha, lam = 60, 0.10, 1.5
P = int(math.exp(alpha*N)); X = rng.standard_normal((P, N)); s = (X**2).sum(1)/N; S = s.max(); M = math.sqrt(S*N)
G = X @ X.T; Gm = G.copy(); np.fill_diagonal(Gm, -np.inf)
F = logsumexp(lam*Gm, axis=1)/lam; margin = s - F/N
worst = dict(a=-9, dist=-9, jac=-9); tested = 0
for mu in np.argsort(margin)[::max(1, P//60)]:
    g = margin[mu]
    if g <= 0.02: continue
    rho = g/(4*math.sqrt(S))
    for _ in range(20):
        u = rng.standard_normal(N); u *= rho*math.sqrt(N)*rng.uniform(0.5, 1.0)/np.linalg.norm(u)
        x = X[mu] + u; a = softmax(lam*(X @ x)); T = a @ X
        Jm = lam*((X - T).T * a) @ (X - T)
        worst["a"] = max(worst["a"], (1 - a[mu])/math.exp(-lam*g*N/2))
        worst["dist"] = max(worst["dist"], np.linalg.norm(T - X[mu])/(2*M*(1 - a[mu]) + 1e-300))
        worst["jac"] = max(worst["jac"], np.linalg.norm(Jm, 2)/(4*lam*M*M*(1 - a[mu]) + 1e-300))
        tested += 1
print(f"sample N={N}, P={P}, lam={lam}: points tested {tested}; largest ratio (1-a_mu)/exp(-lam*gamma*N/2) = {worst['a']:.3g}, "
      f"|T(x)-xi|/(2M(1-a_mu)) = {worst['dist']:.3g}, |DT|/(4 lam M^2 (1-a_mu)) = {worst['jac']:.3g}  (each must be <= 1)")

# %% ---- cell 11 ----
import numpy as np, math
from scipy.special import logsumexp
rng = np.random.default_rng(11)
res = []
for (N, alpha, lam) in [(60, 0.10, 1.5), (40, 0.12, 0.6), (50, 0.15, 3.0)]:
    P = int(math.exp(alpha*N)); X = rng.standard_normal((P, N)); s = (X**2).sum(1)/N; S = s.max(); M = math.sqrt(S*N)
    G = X @ X.T; Gm = G.copy(); np.fill_diagonal(Gm, -np.inf)
    F = logsumexp(lam*Gm, axis=1)/lam; margin = s - F/N
    worst = dict(a=0.0, dist=0.0, jac=0.0, lip=0.0); tested = 0
    for mu in range(P):
        g = margin[mu]
        if g <= 0.01: continue
        rho = g/(4*math.sqrt(S))
        for _ in range(4):
            u = rng.standard_normal(N); u *= rho*math.sqrt(N)*rng.uniform(0.3, 1.0)/np.linalg.norm(u)
            x = X[mu] + u
            logw = lam*(X @ x); logw -= logsumexp(logw)
            da = np.exp(logw); da[mu] = 0.0                    # weights of the other patterns, no cancellation
            one_minus = da.sum()
            dT = da @ (X - X[mu])                               # T(x) - xi_mu
            V = (X - X[mu]) - dT                                # xi_k - T(x)
            w = da.copy(); w[mu] = math.exp(logw[mu])
            Jm = lam*(V.T * w) @ V
            worst["a"] = max(worst["a"], one_minus/math.exp(-lam*g*N/2))
            worst["dist"] = max(worst["dist"], np.linalg.norm(dT)/(2*M*one_minus))
            worst["jac"] = max(worst["jac"], np.linalg.norm(Jm, 2)/(4*lam*M*M*one_minus))
            worst["lip"] = max(worst["lip"], np.linalg.norm(Jm, 2))
            tested += 1
    print(f"N={N}, alpha={alpha}, lam={lam}, P={P}: patterns with margin > 0.01: {int((margin > 0.01).sum())}, points tested {tested}; "
          f"max (1-a_mu)/exp(-lam*gamma*N/2) = {worst['a']:.3g}; max |T(x)-xi|/(2M(1-a_mu)) = {worst['dist']:.3g}; "
          f"max |DT|/(4 lam M^2 (1-a_mu)) = {worst['jac']:.3g}  (each must be <= 1); largest |DT| seen = {worst['lip']:.3g}")
