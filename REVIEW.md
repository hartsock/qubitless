# qubitless — PR #1, External Review Round Two

Reviewed revision: `9a6d1dd`

Repository: https://github.com/hartsock/qubitless

Verdict: REQUEST CHANGES, narrowly scoped to final correctness and reproducibility.

The first remediation round substantially improved the article. Preserve the current voice, thesis, organization and research direction.

Do not repeat the full first-round review or begin a new research phase.

## P1 — Remaining blockers

### R2-01: Regenerate and validate publication artifacts

The committed figures predate the generator changes in fe42b17.

- Install the pinned dependencies.
- Regenerate all seven figures in SVG and PNG.
- Run the complete pytest suite with QUBITLESS_REQUIRE_DEPS=1.
- Commit the regenerated artifacts.
- Ensure both GitHub Actions jobs pass.
- Record the actual test count from the current revision.

If the sandbox cannot execute these operations, mark this finding BLOCKED pending operator execution. Do not mark it resolved based on source changes alone.

### R2-02: Correct crossover semantics

The current implementation identifies the left endpoint of a sign-changing interval and reports it as the crossover.

Distinguish:

- Exact parity.
- A bracketed crossover.
- An interpolated crossover estimate.
- First observed quantum advantage.
- Sustained advantage within the observed domain.
- Proven sustained advantage beyond the observed domain.

Do not infer global sustained advantage from finite samples.

Add regression tests for:

- Tangential equality without a change of advantage.
- Multiple consecutive parity points.
- Quantum advantage throughout the sampled domain.
- Classical advantage throughout.
- Crossovers between samples.
- Multiple changes of advantage.
- Exact equality at the final sample.

Ensure the Figure 4 annotation and article equations use the same semantics.

Also validate polynomial cost overflow and cost-ratio overflow or underflow consistently with the existing exponential cost validation.

### R2-03: Scope the complexity-collapse theorem precisely

Retain C28.

State the promise-class result explicitly:

PromiseP = PromiseBQP implies PromiseNP = QCMA.

Explain the corresponding restriction to total languages.

The simulation applies to verification over classical inputs and classical witnesses. It does not establish deterministic simulation of a verifier receiving an arbitrary unknown quantum state.

Qualify statements about quantum-witness description complexity. Arbitrary quantum witnesses need not have efficiently usable polynomial-size classical descriptions, but some quantum states do.

Remove any suggestion that the entire verification-mechanism axis collapses regardless of witness type.

## P2 — Final quality corrections

### R2-04: Fix the bibliography

The complete author list for arXiv:2602.09385 is:

John Bostanci, Andrew Huang, Vinod Vaikuntanathan.

Title: Separating Quantum and Classical Advice with Good Codes.

Primary source: https://arxiv.org/abs/2602.09385

Latest retrieved version: v2, April 12, 2026.

Replace "Huang, Andrew and others" with the complete author list. Update the bibliography key and ledger consistently if renamed.

This resolves the author-verification item in HANDOFF.md.

### R2-05: Strengthen artifact tests

The existing filename comparison cannot detect stale or incorrect figure contents.

Implement normalized SVG comparison or another documented deterministic content-validation strategy.

Validate the synthetic-model label separately for Figures 3–6.

Ensure the tests fail if:

- A committed figure is replaced by an unrelated image.
- A figure is stale relative to its generator.
- A required illustrative-model label is removed.

Retain the new structural citation-integrity tests.

### R2-06: Final claims-ledger synchronization

Perform a targeted comparison between the corrected article and the associated ledger rows, especially:

- C9: non-Clifford resources are not sufficient for hardness.
- C18: matchgate simulation assumptions.
- C20: hardware baseline and date.
- C22: scope of QSVT dequantization.
- C28: promise-class theorem and quantum-witness qualification.
- C29: general PEPS contraction hardness.

Do not let stronger, outdated statements survive in the ledger after the corresponding article prose is corrected.

Distinguish source verification from structural citation validation.

### R2-07: Publication banner

The original provocative expression can remain as explicitly identified author shorthand.

Ensure the actual published banner visibly identifies it as shorthand, not as a mathematical derivation. An HTML comment alone does not satisfy this requirement.

Prefer rendering the conditional complexity result and independent practical sufficiency hypothesis separately.

## Scope guard

Do not:

- Rewrite the article wholesale.
- Introduce new speculative research directions.
- Attempt to prove P = BQP.
- Add unsupported GPU benchmark results.
- Expand this PR into the workload sufficiency index research program.

## Merge criteria

1. All P1 findings resolved.
2. All required P2 corrections resolved.
3. Current full CI suite passes without skipped required tests.
4. All generated figures are current.
5. Claims ledger, bibliography, article and figures agree.
6. HANDOFF.md accurately records any remaining operator actions.
7. Final review report identifies the evidence for each resolved finding.

Preserve the external review in Git history.

Do not declare completion while operator-dependent acceptance checks remain outstanding.

Once these criteria are satisfied, recommend MERGE and end the remediation cycle.

===

Continue from ac28e60.

The external reviewer has confirmed the updated remote revision and reconciled the four latest commits.

Do not repeat completed work.

- R2-01: Locally resolved; confirm remote CI.
- R2-04: Resolved.
- R2-02, R2-03, R2-05, R2-06, R2-07: Remaining remediation.

Use the previously supplied round-two external review as REVIEW.md and commit it for the historical record.

Address the remaining five findings with narrowly scoped changes and one commit per finding.

Prioritize:

1. Mathematically correct crossover semantics.
2. Precise scope of the promise-class collapse theorem.
3. Actual generated-artifact content validation.
4. Targeted claims-ledger synchronization.
5. Visible qualification of the introductory formula.

Regenerate affected figures, run the complete test suite, and confirm remote CI.

Do not expand the research scope or rewrite unaffected article sections.

Produce a final resolution matrix referencing each finding, its remediation commit, and supporting evidence.

The objective is a mergeable and publishable research baseline, not indefinite editorial refinement.
