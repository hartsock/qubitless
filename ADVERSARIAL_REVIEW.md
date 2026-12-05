# Adversarial review

An independent pass that steelmans the case *against* Classical Computational
Sufficiency. The table identifies the decision, sampling, witness or engineering question
addressed by each objection.

> The full argument lives in §7 of the essay, *The strongest arguments against
> classical sufficiency*. This file is a working index of those objections.

## The objections (all from §7)

| # | Objection | Attacks | Steelman | Honest hedge (in §7) |
|---|-----------|---------|----------|----------------------|
| 1 | **Oracle worlds** (Raz–Tal) | P2, decision tractability | One quantum query gives inverse-logarithmic distinguishing advantage. Reductions yield an oracle with BQP outside PH. | The unrelativized question stays open. |
| 2 | **Quantum witnesses** | Power of QMA witnesses | Classical-oracle separations distinguish QMA from QCMA. | NP = QCMA could coexist with QCMA strictly contained in QMA. |
| 3 | **Factoring** | P2 candidate and P3 workload | Shor gives a polynomial-time quantum algorithm. A classical polynomial-time algorithm remains unknown. | A lower bound and a deadline-specific hardware comparison are separate open questions. |
| 4 | **BosonSampling hardness** | Efficient sampling | Exact classical sampling from the ideal distribution in polynomial time would collapse PH. | Approximate sampling requires further assumptions. The theorem concerns distributions. |
| 5 | **Dequantization** | P3 for specific benchmarks | Tensor networks and approximate samplers challenge classical baselines for experiments including Gaussian BosonSampling. | Matching selected observables leaves the full joint distribution open. |
| 6 | **Nature’s own problems** | P3 for physics workloads | Worst-case Local Hamiltonian is QMA-complete. Learning from quantum experiments can confer a quantum advantage. | Practical relevance depends on the instance family, input access and requested output. |
| 7 | **Fault-tolerant factoring estimates** | P3 | The RSA-2048 designs trade about 20 million qubits for eight hours against fewer than one million for under a week. | Both estimates price one side at a single key size. Locating a crossover requires comparable classical costs across sizes. |

## What survives

For a specified workload, a measured classical pass answers whether the
available machine meets the user's requirements. Estimating a relative
advantage additionally requires a matched quantum cost. Section 8 records
those results separately and defines how to count passes, misses and
inconclusive trials across a declared workload set.
