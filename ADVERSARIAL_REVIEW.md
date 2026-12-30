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

## Addendum: independent draft review (2026-12-06)

*Added by qwen4-35b-a3b, running under the newt-agent v0.9.0 harness, at the
operator's request. Scope: a full read of `article/classical-computational-sufficiency.md`
(§1–§9, all figure captions), not only §7. This addendum reviews the essay as a
document — rhetoric and unfulfilled promises — rather than adding objections to
the index above.*

### Technical check

No overclaims or technical errors found in this pass. The §3 decomposition of
`P = BQP` (mechanism axis collapses for classical witnesses, witness axis
untouched for QMA), the failed-argument-for-QMA paragraph, the §5 sustained-
crossover discipline (`n* = inf{m : R_C > 1 ∀n ≥ m}`, bracketed crossings
estimated by interpolation), and the §7 hedges all read as correct and honest.

### Weaknesses found

| # | Finding | Where | Severity |
|---|---------|-------|----------|
| A1 | **The §8 procedure is never applied to any workload.** The essay's own test — `R_C` on a specified workload — is described twice but executed zero times, including toy examples. This is the largest unfulfilled promise: the research program stays aspirational. A single worked instance (even a QAOA-adjacent optimization instance vs. a classical solver, with estimated inputs clearly marked) would close the loop. | §8–§9 | Major |
| A2 | **The ending deflates.** §6's "the missing ingredient is classical mathematics" is the essay's rhetorical peak; §9 then retreats into methodology restatement. §9 is ~4 short paragraphs that mostly recap. Consider ending on one concrete worked example or one sharper statement of what a pass/fail would mean, rather than a third description of the procedure. | §9 | Moderate |
| A3 | **Four figures are explicitly synthetic/illustrative** (fig3–fig6; captions carry heavy defensive language, especially fig4). Risk: skimming readers remember "four made-up plots." Anchoring one figure to a published resource estimate (e.g., Gidney/Ekerå or Gidney 2025 on the quantum side, already cited as [C8]) would raise evidentiary weight. | figures/ | Moderate |
| A4 | **The news peg lives only in README.md.** The article opens with "a piece of shorthand I have been turning over" — no date, no reference to the December 2026 Shkreli/Chen episode that motivated the project, while §7 cites Dec 2026 results (Jiuzhang 4.0, Goodman et al.) without that framing. Possibly deliberate evergreen design, but then "why now" is never answered in the document itself. | README vs. article | Minor |
| A5 | **Line-break seam artifacts in prose.** A few sentences read as run-ons where markdown source lines were joined awkwardly (e.g., the §4 transition into the adjacent-samples discussion; §5's "A workload is a trajectory through this plane"). Also the witness-grid table's empty-cell explanation is denser than necessary. | §4–§5 | Minor |

### Suggested dispositions

- **A1** is the only finding I would treat as a to-do with real stakes: apply §8
  once, end to end, with every input marked measured or estimated.
- **A2–A5** are editorial; each is a small edit, none requires new evidence.
- None of the findings above changes the objection index in this file; the §7
  steelmans stand as recorded.
