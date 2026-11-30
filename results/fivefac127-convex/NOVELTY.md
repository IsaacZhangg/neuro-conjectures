# Novelty audit

Checked 2026-11-29, before any proof or search work. Target 28 of
[docs/candidates.md](../../docs/candidates.md) (screening list #103), claimed
here on branch `feat/fivefac127-convex`.

**Verdict: open.** No paper, preprint, report or data file we could find
decides whether FiveFac127 is open convex.

## The code

From the census data file `Results/FiveFac_WIRE_WHEEL_6.sage` of
github.com/aruysdeperez/WheelsCode (commit 4606072, 2021-07-18), record
`'id': 'FiveFac127'`:

    'sc': [[1,2],[1,3],[1,4,5],[4,5,6],[2,3,4,6]]
    'C':  [[1,2],[1,3],[1,4,5],[4,5,6],[2,3,4,6],[4,6],[3],[1],[2],[],[4,5]]
    'solved': 0, 'wheel': 0, 'wheelframe': 0, 'sprocket': 0, 'wirewheel': 0,
    'reduced': 1, 'indecomposable': 1

This is the code C = {2346, 145, 456, 12, 13, 45, 46, 1, 2, 3, ∅} of the
candidate entry. It is the minimal code of its simplicial complex, so it has
no local obstruction. It is not max-intersection-complete: the three maximal
codewords 2346, 145 and 456 meet in {4}, which is not a codeword. No wheel was
found by any of the census's three wheel searches.

## What is known

| Source | What it says about this code |
| :-- | :-- |
| Ruys de Perez, Matusevich & Shiu, "Wheels", Adv. Appl. Math. 150 (2023) 102567, arXiv:2108.04995, Table 1 and Appendix A.1 | Lists it among 96 reduced, indecomposable five-maximal six-neuron codes of unknown convexity (no local obstruction, not MIC, no wheel found). It is the first code of Appendix A.1. |
| Ahmed, Crepeau, Flores, Isekenegbe, Perez & Shiu, arXiv:2510.20323 (Oct 2025), Remark 2.33 | Calls the convexity status of those 96 codes unknown, and also whether they contain wheels. Suggests them as a starting point for codes with more than four maximal codewords. |
| Prabhakar, "Counterexamples to Jeffs' Conjecture on Convex Neural Codes", S.-T. Yau High School Science Award report, Sept 15 2026 (yau-assets.yau-science-awards.org), Section 8, Table 2, Appendix A | An absorption criterion shows three of the 96 five-facet unknowns non-convex: FiveFac499, 505 and 511. Section 11: "the other 1,737 undecided census codes remain unresolved." 127 is not among the flagged codes and is not shown convex. |

## What we searched

- Firecrawl research index (arXiv and others), 2023 to now: "convexity of
  neural codes with five maximal codewords six neurons unknown census wheels"
  and related phrasings. Only the papers above bear on the question.
- Firecrawl web search for the census files and "FiveFac" identifiers; GitHub
  repository and code search for the census data (found WheelsCode, last
  commit 2021).
- Full text of Prabhakar's report (all 24 pages) and the relevant sections of
  arXiv:2510.20323.
- Exa was not reachable from this session (proxy error), so Firecrawl was used.

## What would be new

Either an explicit open convex realization of C in some ℝ^d, or a proof that
none exists. Either one removes this code from the unknown list of the census.
A realization would also show that the code has no wheel (wheels obstruct
convexity), which Remark 2.33 lists as unknown too.
