# Write-up, second version (December 2026)

[Result](../README.md) · [Lean scope](../FORMALIZATION.md)

The write-up of this result as a single paper, 21 pages. Sections 1 to 6
restate the static threshold of [PROOF.md](../PROOF.md) with their own
numbering, and prove it with a margin. Section 7 is new: it relates the
static criterion to the retrieval dynamics (Theorems 3 and 4, Corollary 5).
Lemma, proposition and theorem numbers in
[FORMALIZATION.md](../FORMALIZATION.md) are those of this write-up.

Sections 3, 5 and 7 have not been independently reviewed. The two agent
reviews in [REVIEW.md](../REVIEW.md) cover PROOF.md only.

## Files

- [dense_am_capacity_note_v2.pdf](dense_am_capacity_note_v2.pdf): the write-up.
- [dense_am_capacity_note_v2.tex](dense_am_capacity_note_v2.tex): its source.
  It builds with pdflatex next to the two figures.
- [fig_static.png](fig_static.png): Figure 1, the static criterion at
  λ = ∞ and λ = 0.3, drawn from sim.json.
- [fig_dynamics.png](fig_dynamics.png): Figure 2, retrieval by the dynamics
  against the static margin.
- [sim.py](sim.py), [sim.json](sim.json): Monte Carlo for Figure 1, fixed
  seed, with its recorded output.
- [simulation_cells.py](simulation_cells.py): the code cells run for the
  dynamics part, in the order they were run, with fixed seeds. They were run
  in one Python session that sets `CS_WORKDIR` and loads plotting helpers,
  so the file is a record of what was run and not a script that runs as it
  stands. The one change from what was run is the path of sim.json.
- [probe_runs_meta.json](probe_runs_meta.json): seed and settings of the
  runs behind Figure 2. The per-probe arrays (1.3 MB) are not committed;
  cell 3 regenerates them from the seed.
- [ensemble_check.json](ensemble_check.json): recorded output of the
  whole-ensemble check quoted in Section 8.

The simulations are supporting evidence only and do not set the status.
