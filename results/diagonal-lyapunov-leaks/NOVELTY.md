# Novelty audit

Audit date: 2026-11-30, before any proof or search work. Done by an AI agent
(Firecrawl web search, paper search, citation graph and full-text queries of
the two papers below; Exa was unavailable because of a proxy error).

## Verdict: open (before the work)

No proof or counterexample was found. Target 38 in `docs/candidates.md` is
still open as of this date.

## Target

Betteti, Retnaraj, Davydov, Cortés and Bullo, "Competition, stability, and
functionality in excitatory-inhibitory neural circuits", arXiv:2512.05252
(v2, 3 June 2026), Conjecture 1 ("LDS implies global asymptotic stability of
the firing rate"), read in full text: for the firing-rate network
ẋ = −Dx + Φ(Wx + u) with D ≻ 0 diagonal and slope-restricted, increasing,
bounded activation, "W − D ∈ LDS" should imply that "for each input u, the
unique equilibrium point of the network is globally asymptotically stable on
𝒳". The specialization here is Φ = clip to [0, 1] (the linear-threshold
network, LTN) with box 𝒳 = ∏[0, 1/dᵢ].

## What is known

| Work | What it shows | Bearing |
| :-- | :-- | :-- |
| Betteti et al., arXiv:2512.05252 (read) | Unique equilibrium under LDS (P-matrix / Clarke homeomorphism). GAS proved when W and D commute, which includes D = dI. Monte Carlo: 100% convergence for n = 3, 4, 5. The authors say the Lur'e–Postnikov argument of Forti and Tesi does not carry over "due to the different position of the non-linearity" | States the conjecture; D ∝ I is known |
| Retnaraj, Betteti, Davydov, Bullo and Cortés, "Timescale Limits of Linear-Threshold Networks", arXiv:2604.16710 (read) | Restates it as their Conjecture 1 for the LTN and calls it "a long-standing conjecture" since Forti and Tesi 1995. Proves GES of the fast projected limit and GAS of the slow hard-selector limit of a τ-family; says this "does not resolve Conjecture 1" | Still open in April 2026 |
| Forti and Tesi, IEEE TCAS-I 42(7), 1995 (cited in both) | Voltage (Hopfield-type) model ẏ = −Dy + Tg(y) + I: LDS gives absolute stability for every diagonal D | Different model; the rate model does not reduce to it unless DW = WD |
| Gokhale, Proskurnikov, Kawano and Bullo, arXiv:2604.00119 (abstract) | Sharp LMI conditions for contractivity of firing-rate networks | Contraction is stronger than LDS; does not settle the conjecture |
| Repository result total-hurwitz-ges (commit ccc0e92) | A totally Hurwitz 3-neuron LTN with D = I and an unstable equilibrium on a threshold | That −I+W is not LDS; it shows the mechanism a counterexample here would have to use |

Searches run (2026-11-30): "linear-threshold network heterogeneous
dissipation Lyapunov diagonal stability global asymptotic stability
conjecture proof"; "global stability firing-rate network diagonal dissipation
matrix not commuting with synaptic matrix Lyapunov diagonally stable W-D"
(2025-12 onward); citers of arXiv:2512.05252 and arXiv:2604.16710 (the
citation graph returned none). Nothing later than arXiv:2604.16710 addresses
the conjecture.

## What would be new

A proof for all positive diagonal D (or for a meaningful class, such as
n = 3, or Dale networks with signed columns), or an explicit (D, W, u) with
W − D LDS for which the equilibrium is not Lyapunov stable or does not
attract all of 𝒳.

Known easy parts, not claimed as new: existence and uniqueness of the
equilibrium (Betteti et al., Proposition 4); D ∝ I and DW = WD (their
Theorem 3).

## After the work (2026-11-30)

Result: proved for every positive diagonal D (PROOF.md). Follow-up searches
(paper search for linear-threshold networks with heterogeneous dissipation
and LDS since 2025-06, for regularized gap functions as Lyapunov functions of
scaled projection networks, and citers of both source papers) found no
earlier proof. The tool is classical: Fukushima's regularized gap function
(1992) and its use as a Lyapunov function for projection dynamics (Xia and
Wang 2000 and later work on projection neural networks). What is new is its
weighted form in the variable y = Dx, where the leak rates enter only through
a term of fixed sign, so no relation between D and W is needed. Known parts
not claimed as new: existence and uniqueness of the equilibrium, and the case
DW = WD.
