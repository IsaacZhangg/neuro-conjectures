# Monte Carlo runs

One file per run of [mc_estimate.py](../mc_estimate.py), named
mc_n{n}_s{seed}.json, with `python mc_estimate.py n K depth seed`. Each
file holds, per level k, the estimate q and its standard error, the counts
of the sample kinds (ok: no extra point; x1 or xmany: one or several extra
points; e0: e₀ in the closure of S; dep: S itself dependent) and the sizes of
the circuits found. mc_n8_s13.json was rebuilt from the run log, because the
run was stopped after its top level. [mc_summary.py](../mc_summary.py) turns
them into [mc_results.json](../mc_results.json).
