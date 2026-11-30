# Census unknowns: automated open-convex realization search

Generated 2026-11-30 07:50 UTC by `search.py --summary`.

Every realization counted here passed `verify.py` (exact rational arithmetic: an exact witness
point for every codeword, an exact Farkas/Motzkin certificate for every empty atom search leaf,
all 64 atoms). Re-check with `python3 verify.py` (all) or `python3 verify.py --quick`.

## Counts

| family | census unknowns | Prabhakar non-convex | attacked | solved | d=2 | d=3 | d=4 |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| FiveFac | 96 | 3 | 93 | 43 | 17 | 26 | 0 |
| SixFac | 535 | 18 | 0 | 0 | 0 | 0 | 0 |
| SevenFac | 1169 | 42 | 0 | 0 | 0 | 0 | 0 |

## FiveFac

Solved (43): 127 (d=3), 161 (d=3), 170 (d=3), 171 (d=3), 211 (d=3), 216 (d=3), 288 (d=3), 290 (d=2), 291 (d=3), 330 (d=3), 333 (d=3), 362 (d=2), 363 (d=2), 364 (d=3), 371 (d=2), 375 (d=3), 378 (d=3), 380 (d=2), 381 (d=3), 382 (d=3), 394 (d=3), 398 (d=3), 405 (d=3), 476 (d=3), 504 (d=2), 515 (d=2), 521 (d=3), 532 (d=3), 544 (d=3), 554 (d=2), 556 (d=2), 578 (d=2), 581 (d=2), 598 (d=2), 608 (d=2), 613 (d=2), 624 (d=2), 630 (d=3), 659 (d=2), 664 (d=2), 674 (d=3), 677 (d=3), 686 (d=3)

Attacked, not solved (50): 282 (d=2/3/4, 19 min), 289 (d=2/3/4, 19 min), 297 (d=2/3/4, 19 min), 299 (d=2/3/4, 19 min), 349 (d=2/3/4, 19 min), 353 (d=2/3/4, 19 min), 355 (d=2/3, 9 min), 358 (d=2/3, 9 min), 367 (d=2/3, 9 min), 369 (d=2/3, 9 min), 399 (d=2/3, 9 min), 430 (d=2/3, 9 min), 454 (d=2/3, 9 min), 459 (d=2/3, 9 min), 460 (d=2/3, 9 min), 463 (d=2/3, 9 min), 464 (d=2/3, 9 min), 477 (d=2/3, 9 min), 478 (d=2/3, 9 min), 500 (d=2/3, 9 min), 508 (d=2/3, 9 min), 510 (d=2/3, 9 min), 516 (d=2/3, 9 min), 518 (d=2/3, 9 min), 523 (d=2/3, 9 min), 524 (d=2/3, 9 min), 527 (d=2/3, 9 min), 533 (d=2/3, 9 min), 543 (d=2/3, 9 min), 548 (d=2/3, 9 min), 588 (d=2/3, 9 min), 589 (d=2/3, 9 min), 590 (d=2/3, 9 min), 591 (d=2/3, 9 min), 594 (d=2/3, 9 min), 595 (d=2/3, 9 min), 596 (d=2/3, 9 min), 610 (d=2/3, 9 min), 612 (d=2/3, 9 min), 614 (d=2/3, 9 min), 617 (d=2/3, 9 min), 618 (d=2/3, 9 min), 619 (d=2/3, 9 min), 639 (d=2/3, 9 min), 647 (d=2/3, 9 min), 648 (d=2/3, 9 min), 651 (d=2/3, 9 min), 660 (d=2/3, 9 min), 680 (d=2/3, 9 min), 681 (d=2/3, 9 min)

## Negative controls (Prabhakar 2026 non-convex codes)

6 runs on 3 control codes, 30 min of search in total; accepted: 0 (as it must be).

FiveFac499 d=3: zero-loss 0, float-reject 0, exact-reject 0, FiveFac499 d=4: zero-loss 0, float-reject 0, exact-reject 0, FiveFac505 d=3: zero-loss 0, float-reject 0, exact-reject 0, FiveFac505 d=4: zero-loss 0, float-reject 0, exact-reject 0, FiveFac511 d=3: zero-loss 0, float-reject 0, exact-reject 0, FiveFac511 d=4: zero-loss 0, float-reject 0, exact-reject 0

## Sanity: max-intersection-complete census codes (known convex)

FiveFac2 d=3: solved (8s), FiveFac11 d=3: solved (4s), FiveFac12 d=3: solved (4s), FiveFac16 d=3: solved (6s), FiveFac17 d=3: not solved (120s), FiveFac21 d=3: solved (5s), FiveFac24 d=3: solved (11s), FiveFac33 d=3: not solved (120s)

## Method

**Model (search.py).** In R^d every non-empty codeword c gets a cluster: a centre p_c on the grid
(1/1000)Z^d, fattened to a small rational simplex S_c (random rotation, adjustable radius). The
simplex is shared exactly by every U_i with i in c. Then

    U_i = int conv( S_c : i in c, plus "extra-label" clusters ) cap (0-2 rational cut halfspaces),

and a neuron j may be *derived* from a neuron i (U_j = U_i cap cut); this realises forced
containments U_j subset U_i and covers such as U_4 subset U_5 cup U_6. Seeds: sunflower detection
(a codeword c and petals P subset c such that every codeword containing two petals contains c:
c gets a big simplex W and the petal clusters go just beyond distinct facets of W, as in the hand
construction of FiveFac127), cover seeding (hitting sets of the codewords above a non-codeword
face) and derived-neuron seeding (forced containments).

**Loss.** About 5-6k sample points: cluster centres, points around each cluster, random points in
every hull, points on hull facets/edges/vertices and on cut planes (so lower-dimensional atoms are
seen; "inside" means depth > 1e-9, so a point on a shared boundary plane is outside an open set),
and points spread over every pairwise and triple intersection polytope (qhull halfspace
intersection). Loss = number of sample points whose pattern is not a codeword + 25 per codeword
not seen + guidance terms. Simulated annealing over centres, rotations, radii, extra labels, cuts
(including exactly shared or complementary cuts) and derivations.

**Acceptance.** Loss 0 triggers a floating-point LP search over all 64 atoms (HiGHS); agreement
triggers the exact check (verify.verify_entry), which is the only acceptance criterion.

**Exact verifier (verify.py).** Input: rational H-representations U_i = {x : a.x < b}. For each
sigma, atom(sigma) is decided by a depth-first search over "one violated facet row per j not in
sigma", with relevance pruning (drop j whose U_j misses the current region) and forward checking
(branch on the neuron with fewest feasible rows). Each mixed strict/non-strict system is decided
by an exact rational simplex method (Fractions, Bland's rule) on max t s.t. a.x + t <= b (strict
rows), and every answer is certified: a rational witness point checked directly, or a
Farkas/Motzkin vector y >= 0 with G^T y = e_t, h.y <= 0 (or a ray) checked directly. Every atom
witness is re-checked by direct membership, stored witnesses are re-checked, and a floating-point
Monte-Carlo cross-check (40k+ points) must find no point whose pattern lies outside the code.

## Running log (search_log.jsonl, newest last)

- 2026-11-30 02:03:43 FiveFac216 d=3 SOLVED (234s, restarts 2, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 02:04:13 FiveFac288 d=3 SOLVED (30s, restarts 1, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 02:04:48 FiveFac170 d=3 SOLVED (300s, restarts 4, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 02:04:49 FiveFac282 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:09:13 FiveFac289 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:09:48 FiveFac290 d=3 no (300s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:09:49 FiveFac291 d=3 no (300s, restarts 5, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:14:13 FiveFac297 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:14:46 FiveFac333 d=3 SOLVED (33s, restarts 1, zero-loss 3, float-reject 2, exact-reject 0)
- 2026-11-30 02:14:49 FiveFac299 d=3 no (300s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:14:49 FiveFac330 d=3 no (300s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:19:46 FiveFac349 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:19:49 FiveFac353 d=3 no (300s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:19:49 FiveFac355 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:24:47 FiveFac358 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:24:49 FiveFac362 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:24:49 FiveFac363 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:26:32 FiveFac364 d=3 SOLVED (105s, restarts 2, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 02:29:49 FiveFac367 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:29:49 FiveFac369 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:30:17 FiveFac378 d=3 SOLVED (27s, restarts 1, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 02:30:18 FiveFac375 d=3 SOLVED (29s, restarts 1, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 02:30:56 FiveFac381 d=3 SOLVED (38s, restarts 1, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 02:31:22 FiveFac382 d=3 SOLVED (26s, restarts 1, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 02:31:32 FiveFac371 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:35:17 FiveFac380 d=3 no (300s, restarts 2, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:36:01 FiveFac394 d=3 SOLVED (279s, restarts 3, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 02:36:46 FiveFac398 d=3 SOLVED (314s, restarts 2, zero-loss 5, float-reject 4, exact-reject 0)
- 2026-11-30 02:40:17 FiveFac399 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:40:33 FiveFac405 d=3 SOLVED (271s, restarts 1, zero-loss 21, float-reject 20, exact-reject 0)
- 2026-11-30 02:41:46 FiveFac430 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:45:17 FiveFac454 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:45:33 FiveFac459 d=3 no (300s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:46:46 FiveFac460 d=3 no (300s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:48:39 FiveFac476 d=3 SOLVED (112s, restarts 1, zero-loss 2, float-reject 1, exact-reject 0)
- 2026-11-30 02:50:17 FiveFac463 d=3 no (300s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:50:33 FiveFac464 d=3 no (300s, restarts 2, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:53:39 FiveFac477 d=3 no (300s, restarts 2, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:55:17 FiveFac478 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:55:33 FiveFac500 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 02:58:39 FiveFac504 d=3 no (300s, restarts 5, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:00:17 FiveFac508 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:00:34 FiveFac510 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:03:39 FiveFac515 d=3 no (300s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:05:18 FiveFac516 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:05:34 FiveFac518 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:08:34 FiveFac521 d=3 SOLVED (295s, restarts 3, zero-loss 3, float-reject 2, exact-reject 0)
- 2026-11-30 03:10:18 FiveFac523 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:10:34 FiveFac524 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:13:34 FiveFac527 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:15:31 FiveFac532 d=3 SOLVED (313s, restarts 4, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 03:15:34 FiveFac533 d=3 no (300s, restarts 2, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:16:27 FiveFac544 d=3 SOLVED (56s, restarts 1, zero-loss 4, float-reject 3, exact-reject 0)
- 2026-11-30 03:18:34 FiveFac543 d=3 no (300s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:20:34 FiveFac548 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:21:27 FiveFac554 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:23:35 FiveFac556 d=3 no (300s, restarts 2, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:25:34 FiveFac578 d=3 no (300s, restarts 2, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:26:27 FiveFac581 d=3 no (300s, restarts 2, zero-loss 16, float-reject 16, exact-reject 0)
- 2026-11-30 03:28:35 FiveFac588 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:30:35 FiveFac589 d=3 no (300s, restarts 2, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:31:27 FiveFac590 d=3 no (300s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:33:35 FiveFac591 d=3 no (300s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:35:35 FiveFac594 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:36:27 FiveFac595 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:38:35 FiveFac596 d=3 no (300s, restarts 2, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:40:35 FiveFac598 d=3 no (300s, restarts 2, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:41:28 FiveFac608 d=3 no (300s, restarts 1, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:43:35 FiveFac610 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:45:35 FiveFac612 d=3 no (300s, restarts 2, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:46:28 FiveFac613 d=3 no (300s, restarts 2, zero-loss 15, float-reject 15, exact-reject 0)
- 2026-11-30 03:48:36 FiveFac614 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:50:35 FiveFac617 d=3 no (300s, restarts 5, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:51:28 FiveFac618 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:53:36 FiveFac619 d=3 no (300s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:54:10 FiveFac630 d=3 SOLVED (162s, restarts 1, zero-loss 10, float-reject 9, exact-reject 0)
- 2026-11-30 03:55:35 FiveFac624 d=3 no (300s, restarts 2, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:58:36 FiveFac639 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 03:59:10 FiveFac647 d=3 no (300s, restarts 2, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:00:36 FiveFac648 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:03:36 FiveFac651 d=3 no (300s, restarts 2, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:04:10 FiveFac659 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:05:36 FiveFac660 d=3 no (300s, restarts 2, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:05:49 FiveFac674 d=3 SOLVED (98s, restarts 1, zero-loss 3, float-reject 2, exact-reject 0)
- 2026-11-30 04:06:58 FiveFac677 d=3 SOLVED (82s, restarts 1, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 04:08:36 FiveFac664 d=3 no (300s, restarts 2, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:10:49 FiveFac680 d=3 no (300s, restarts 2, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:11:58 FiveFac681 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:12:35 FiveFac686 d=3 SOLVED (239s, restarts 2, zero-loss 6, float-reject 5, exact-reject 0)
- 2026-11-30 04:21:44 FiveFac291 d=3 SOLVED (54s, restarts 2, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 04:30:50 FiveFac290 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:30:50 FiveFac290 d=4 no (300s, restarts 1, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:30:50 FiveFac282 d=3 no (300s, restarts 5, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:30:50 FiveFac282 d=4 no (300s, restarts 1, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:30:50 FiveFac289 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:30:50 FiveFac289 d=4 no (300s, restarts 1, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:31:45 FiveFac297 d=3 no (300s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:31:45 FiveFac297 d=4 no (300s, restarts 1, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:34:28 FiveFac330 d=3 SOLVED (217s, restarts 2, zero-loss 9, float-reject 8, exact-reject 0)
- 2026-11-30 04:40:50 FiveFac349 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:40:50 FiveFac349 d=4 no (300s, restarts 1, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:40:50 FiveFac299 d=3 no (300s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:40:50 FiveFac299 d=4 no (300s, restarts 1, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:41:45 FiveFac353 d=3 no (300s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:41:45 FiveFac353 d=4 no (300s, restarts 1, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:44:17 FiveFac290 d=2 SOLVED (24s, restarts 1, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 04:48:30 FiveFac297 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:48:30 FiveFac282 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:48:30 FiveFac289 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:48:30 FiveFac299 d=2 no (240s, restarts 5, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:52:30 FiveFac349 d=2 no (240s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:52:30 FiveFac355 d=2 no (240s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:52:30 FiveFac353 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:52:30 FiveFac358 d=2 no (240s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:53:23 FiveFac363 d=2 SOLVED (53s, restarts 1, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 04:53:59 FiveFac371 d=2 SOLVED (36s, restarts 1, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 04:54:07 FiveFac362 d=2 SOLVED (97s, restarts 1, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 04:54:14 FiveFac380 d=2 SOLVED (14s, restarts 1, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 04:56:30 FiveFac367 d=2 no (240s, restarts 5, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:56:30 FiveFac369 d=2 no (240s, restarts 5, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:58:07 FiveFac399 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 04:58:14 FiveFac430 d=2 no (240s, restarts 5, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:00:30 FiveFac454 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:00:30 FiveFac459 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:02:07 FiveFac460 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:02:14 FiveFac463 d=2 no (240s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:04:30 FiveFac464 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:04:30 FiveFac477 d=2 no (240s, restarts 5, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:06:07 FiveFac478 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:06:14 FiveFac500 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:07:20 FiveFac504 d=2 SOLVED (170s, restarts 2, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 05:08:05 FiveFac515 d=2 SOLVED (110s, restarts 3, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 05:08:30 FiveFac508 d=2 no (240s, restarts 5, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:10:07 FiveFac510 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:11:20 FiveFac516 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:12:05 FiveFac518 d=2 no (240s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:12:30 FiveFac523 d=2 no (240s, restarts 5, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:14:07 FiveFac524 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:15:20 FiveFac527 d=2 no (240s, restarts 5, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:16:02 FiveFac554 d=2 SOLVED (41s, restarts 1, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 05:16:05 FiveFac533 d=2 no (240s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:16:25 FiveFac578 d=2 SOLVED (20s, restarts 1, zero-loss 2, float-reject 1, exact-reject 0)
- 2026-11-30 05:16:30 FiveFac543 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:17:21 FiveFac556 d=2 SOLVED (79s, restarts 2, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 05:18:07 FiveFac548 d=2 no (240s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:20:28 FiveFac581 d=2 SOLVED (242s, restarts 4, zero-loss 2, float-reject 1, exact-reject 0)
- 2026-11-30 05:20:31 FiveFac588 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:21:21 FiveFac589 d=2 no (240s, restarts 5, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:22:07 FiveFac590 d=2 no (240s, restarts 6, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:24:28 FiveFac591 d=2 no (240s, restarts 5, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:24:31 FiveFac594 d=2 no (240s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:24:37 FiveFac598 d=2 SOLVED (9s, restarts 1, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 05:25:16 FiveFac608 d=2 SOLVED (45s, restarts 1, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 05:25:21 FiveFac595 d=2 no (240s, restarts 5, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:26:08 FiveFac596 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:26:10 FiveFac613 d=2 SOLVED (49s, restarts 1, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 05:28:37 FiveFac610 d=2 no (240s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:29:16 FiveFac612 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:30:08 FiveFac614 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:30:10 FiveFac617 d=2 no (240s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:30:20 FiveFac624 d=2 SOLVED (12s, restarts 1, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 05:32:37 FiveFac618 d=2 no (240s, restarts 5, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:33:16 FiveFac619 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:34:10 FiveFac639 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:34:20 FiveFac647 d=2 no (240s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:34:41 FiveFac659 d=2 SOLVED (30s, restarts 1, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 05:34:56 FiveFac664 d=2 SOLVED (15s, restarts 1, zero-loss 1, float-reject 0, exact-reject 0)
- 2026-11-30 05:36:37 FiveFac648 d=2 no (240s, restarts 3, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:37:16 FiveFac651 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:38:20 FiveFac660 d=2 no (240s, restarts 2, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:38:56 FiveFac680 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
- 2026-11-30 05:40:37 FiveFac681 d=2 no (240s, restarts 4, zero-loss 0, float-reject 0, exact-reject 0)
