# Methods

## Proof

Write x = c + y + z with c the circumcenter of P, y in the direction space L
of P and z orthogonal to it. Inside the prism the outside patterns carry total
softmax weight τ ≤ (n − |J|)e^{−βγ}, and the fixed-point equation splits into
an equation on L driven by the log-sum-exp potential Φ of the centred
vertices and a tiny orthogonal equation. Because ∇Φ is a diffeomorphism onto
the relative interior of P − c, every fixed point sits within O(1/β) of c, and
in the rescaled variable u = βy the equation is a contraction near the
minimizer of Φ. That gives at most one fixed point, exactly one when c lies in
relint P_η, and none when it lies outside P_η. A Weyl eigenvalue argument gives
the Morse index, and compactness gives the global count. Full proof in
[PROOF.md](PROOF.md).

## Numerics

[check.py](check.py) (helpers in [fplib.py](fplib.py)) uses grid-started damped
Newton on f_β(x) − x with step capped at 0.5/β, then deduplicates roots.
Grid spacing is 0.3/β, finer than the scale on which fixed points sit apart.

- **S1.** Lemma 2 on random simplices whose facets are separated: the
  circumcenter is never outside the relative interior (922 configurations in
  the full run). It also checks the tetrahedron example.
- **S2.** Ten seeds of admissible configurations (d = 3 or 4, |J| = 3, n = 7),
  η halfway between η_c and 1, ε = 0.05, β = 40, 80, 160, 320. Asserts exactly
  one fixed point in the prism and two Jacobian eigenvalues above 1 at the
  largest β, and records the distance of βy from u*. Two seeds have no fixed
  point in the prism at β = 40 and 80 and exactly one from β = 160; this is the
  large-β threshold of the theorem, not a counterexample.
- **S3.** Obtuse triangles (c far outside P): no fixed point in the prism for
  η = 0.5, 0.9, 0.99, five seeds.
- **S4.** Global count. In d = 2 (full grid of the disc) and d = 3 (unit
  sphere, n = 5, configurations whose critical points all have relative
  interior margin and nearest-pattern gap above 0.1), the fixed points of f_β
  match the critical points of the distance function one to one, with Morse
  index equal to the dimension of the face, and the signed count
  Σ(−1)^index is 1.

Run `python check.py --quick` (about one minute) or `python check.py` (full,
several minutes; writes [check-output.json](check-output.json)). The full run
was done on the cloud machine, not on a laptop. Install with
`uv venv && uv pip install -r requirements.txt`.
