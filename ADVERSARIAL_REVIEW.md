# Adversarial review

An independent pass that steelmans the case *against* Classical Computational
Sufficiency. Each objection is welded to the exact proposition (P1 computability /
P2 tractability / P3 practical sufficiency) it challenges, so it can only
undercut that one level.

> The full argument lives in §7 of the essay, *The strongest arguments against
> classical sufficiency*. This file is a working index of those objections.

## The objections (all from §7)

| # | Objection | Attacks | Steelman | Honest hedge (in §7) |
|---|-----------|---------|----------|----------------------|
| 1 | **Oracle worlds** — `BQP ⊄ PH` (Raz–Tal) | P2 tractability | A single quantum query beats the whole polynomial hierarchy; the barrier to proving separation is weak classical lower-bound techniques, not a known QC weakness | An oracle result is not evidence about the unrelativized world |
| 2 | **`QMA ≠ QCMA` separations** — Aaronson–Kuperberg, Natarajan–Nirkhe, Bostanci–Haferkamp–Nirkhe–Zhandry (STOC 2026) | P2 (`NP = QCMA`) | Quantum proofs add power classical witnesses lack, if the separations transfer | Oracle evidence ≠ the real world; relativized separations exist on both sides of such questions |
| 3 | **The factoring gap** — Shor, no classical poly-time algorithm in 30 years | P2; cuts against itself at P3 | Cryptographers bet billions the gap is real | "No known algorithm" isn't a lower bound; primality fell before; at P3 Shor wins the asymptote and loses every reachable `n` |
| 4 | **Sampling collapse theorems** — BosonSampling → PHE collapse (Aaronson–Arkhipov) | P2 conditionally; attacked at P3 empirically | A classically infeasible task that modest hardware already performs | Conditional; approximate versions need more unproved conjectures |
| 5 | **Dequantization at P3** — tensor-network simulation of Gaussian BosonSampling (Oh et al.), sample-and-query recommendation systems (Tang) | P3 empirically | The classical mathematics catches up, undercutting the advantage on its own terms | Catch-up exploits noise/finite size; a large clean device may recover the advantage |
| 6 | **Nature's own problems** — Local Hamiltonian is QMA-complete (Kitaev→Kempe–Kitaev–Regev) | P2 cousin + P3 motivation | The generic physics problem is provably at least as hard as everything `QMA` | Completeness is worst-case; chemists' instances aren't adversarial; dequantization catalog exists |
| 7 | **The engineering moat, wielded backward** — FT resource estimate for factoring 2048-bit RSA (Gidney–Ekerå, revised down) | P3 | Error-correction is *polynomial* overhead; the estimate dropped 20× in 6 years; if `P ≠ BQP`, `n*` exists and moats only delay it | The estimate is a Level III resource gap, not a Level II statement; it confirms the crossover sits past buildable machines |

## What survives

The thesis at Level III does not require proving P2 in its favor. Objections 1–3
and 6 sit at Level II and cannot be spent against a thesis that explicitly does
not assume `P = BQP`. Objections 4 and 5 are empirical and have, so far, been
lost at Level III. Objection 7 is the only one aimed directly at P3 — and it is a
warning, not a disproof: it says Level III answers are time-dependent, which is
why the essay closes with a falsifiable research program (§8) rather than a
verdict.
