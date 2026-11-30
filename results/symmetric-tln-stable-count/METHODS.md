# Methods (plan)

1. Reduce stability to strict local minima of the Lyapunov energy, and to
   ESSs of a zero-diagonal partnership game.
2. Prove exclusion rules for families of stable supports, especially rules
   that use the zero diagonal and uniform drive.
3. Turn the rules into an integer program over antichains of subsets of [n]
   and solve it for small n; match the optimum with explicit networks.
4. Look for an LYM-type inequality from the rules, for an upper bound below
   Sperner for every n.
5. Numerical checks with several random seeds.

## Deviations from plan

- Step 1: the bounds use only necessary conditions for stability (Lemma 1),
  so they also cover degenerate equilibria; the ESS translation was not
  needed in the proofs.
- Step 3: integer programs solved for n = 6, 7 (n = 8 had not finished after
  about 25 minutes when this was written and is not claimed). Realizing the
  11-member patterns at n = 6 by local search failed, and simulated
  annealing (three seeds) found at most 9. These runs are light and were done
  in the cloud workspace, not on a laptop.
- Step 4: a weighted LYM inequality that would have used both rules failed
  (the full set breaks it); the bound uses the level-wise rule plus plain LYM
  instead.
