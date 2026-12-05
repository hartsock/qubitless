# PR #1 — Mathematical and Reproducibility Remediation

Repository: https://github.com/hartsock/qubitless

PR: https://github.com/hartsock/qubitless/pull/1

Review verdict: REQUEST CHANGES before publication.

Preserve the central Classical Computational Sufficiency thesis, the author's voice, and the existing research direction. Do not expand the scope into a new research project during this remediation pass.

## P1 — Required corrections

### 1. Repair the complexity-to-engineering implication

Remove every assertion that P ≠ BQP necessarily implies a practical GPU/QC crossover for a specified workload.

Explicitly distinguish:

- Complexity-class separation.
- Relative asymptotic complexity of known algorithms.
- Proven computational lower bounds.
- Finite-size engineering advantage.

Audit §5, §7 and §8 for related category errors.

### 2. Repair claims-ledger consistency

The retirement note for C3 contradicts the qualified implication currently derived in §3.

Create a new stable claim ID recording:

PromiseP = PromiseBQP implies PromiseNP = QCMA.

Supply a short proof using deterministic simulation of the bounded-error quantum verifier on classical witness inputs.

Clearly distinguish promise classes from total-language restrictions.

### 3. Correct quantum-witness arguments

Distinguish succinct classical descriptions of quantum states from efficiently preparable states and efficiently verifiable classical certificates.

Do not imply that a polynomial-length mathematical description alone establishes membership in QCMA.

### 4. Align Figure 6 and the article

The implemented vertical axis is quantum implementation overhead, not structural quantumness.

Correct the article to describe the implemented model:

R_C(n,h) = n³/h.

Retain structural complexity as a future research direction, not as a variable already represented by this figure.

### 5. Enforce article-to-ledger citation integrity

Extend tests to parse article citations.

Require:

- Every referenced claim ID exists.
- No retired claim is cited.
- Every claim marked used has a corresponding article citation.
- Unused claims are correctly classified.
- Every required bibliography key resolves.
- Duplicate claim IDs fail validation.
- Duplicate bibliography keys fail validation.

Do not claim automated tests establish the semantic validity of cited research.

## P2 — Required quality improvements

### 6. Update the literature

Update the Bostanci–Haferkamp–Nirkhe–Zhandry classical-oracle separation to its STOC 2026 publication status.

Investigate and incorporate, where relevant:

https://arxiv.org/abs/2602.09385

Separating Quantum and Classical Advice with Good Codes.

Separate oracle evidence from unrelativized complexity results.

Do not conflate QMA versus QCMA with NP versus QCMA.

Refresh dated quantum hardware and fault-tolerant resource estimates against primary sources.

### 7. Correct all secondary mathematical overstatements

Audit statements concerning:

- Tensor-network representation versus contraction complexity.
- Matchgate simulation assumptions.
- Non-Clifford resources versus computational hardness.
- Factoring and proven classical lower bounds.
- Decision versus sampling complexity.
- AKS and previously known randomized primality tests.
- Error-correction overhead.
- Quantum state preparation and input access.

Make surgical edits rather than rewriting the article wholesale.

### 8. Correct the banner equation

Preserve the original provocative intuition as prose.

Render the promise-class conjecture and its conditional verification consequence separately from the independent GPU sufficiency hypothesis.

Do not use an implication arrow that purports to derive practical hardware equivalence from complexity-class equality.

### 9. Repair crossover calculations

Extract cost-model and crossover calculations from plotting routines into testable functions.

Distinguish first crossover from sustained crossover.

Test:

- No crossover.
- One crossover.
- Multiple crossovers.
- Exact equality at sampled points.
- Classical advantage throughout.
- Quantum advantage throughout.
- Invalid model inputs.

Never fabricate a crossover by substituting the final plotted value.

### 10. Improve visualization correctness

Figure 1: include BQP ⊆ QCMA and consistently encode witness categories.

Figure 3: validate polynomial models against the article equations.

Figure 4: use the corrected crossover calculation.

Figure 5: retain the query-complexity comparison and add an explicit synthetic implementation-overhead comparison.

Figure 6: validate its parity contour analytically.

All synthetic figures must carry individual, visible illustrative-model labels.

### 11. Strengthen reproducibility

Add:

- Pinned Python version.
- Reproducible dependency lock.
- Deterministic or normalized SVG generation.
- Meaningful generated-artifact consistency tests.
- Per-figure metadata checks.
- GitHub Actions CI.

Ensure missing required dependencies fail CI instead of silently skipping required tests.

## Scope guard

Do not attempt to prove P = BQP.

Do not introduce empirical GPU performance claims without measurements.

Do not convert the blog into vendor advocacy.

Do not begin the proposed workload sufficiency index research in this PR. Record it as future work if useful.

## Acceptance criteria

- All P1 findings resolved.
- Mathematical claims consistent with the ledger.
- Primary-source references updated and verified.
- All figures agree with article descriptions and equations.
- Crossover edge cases tested.
- Clean-environment CI passes.
- Committed figures regenerated.
- README accurately describes guarantees and remaining limitations.
- Independent adversarial review performed after remediation.
- Final review report maps each finding to its fix, evidence and corresponding tests.

Do not self-approve based solely on passing tests. The primary acceptance criterion is the mathematical and evidentiary integrity of the article.
