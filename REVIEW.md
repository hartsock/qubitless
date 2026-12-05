# qubitless — Final External Review

Reviewed HEAD: e1aac4c

Verdict: CONDITIONAL MERGE.

The substantive mathematical, editorial, and architectural findings from the previous two reviews are accepted. Do not reopen them or initiate another broad remediation cycle.

Complete the following narrowly scoped finalization tasks.

## R3-01 — Deterministic SVG generation (P1)

The normalized SVG comparison preserves Matplotlib-generated element identifiers, but the generator does not explicitly configure svg.hashsalt.

Set a stable svg.hashsalt, such as "qubitless-v1".

Verify that independent Python processes generate identical normalized SVG content.

If platform-specific rendering differences remain, establish a documented canonical rendering environment rather than weakening content validation.

## R3-02 — Publication artifact coverage (P2)

PNG validation checks only the file signature, while the article embeds PNG figures.

Preferred resolution: use validated SVG figures in the article, retaining PNGs as convenience exports.

Alternative resolution: implement meaningful PNG content validation against freshly generated artifacts.

Verify compatibility with the intended Jekyll publication pipeline.

## R3-03 — Final mathematical wording (P2)

In the introductory banner, restrict the polynomial-overhead simulation consequence to bounded-error decision computation on classical inputs.

Do not imply efficient classical simulation of arbitrary quantum sampling or quantum-state preparation.

Make this a surgical wording correction.

## R3-04 — Execution acceptance (P1)

Regenerate publication artifacts after R3-01.

Run:

QUBITLESS_REQUIRE_DEPS=1 python -m pytest -v

Record the actual current test count.

Push the final revision and verify both the ledger and full CI jobs pass.

Reconcile HANDOFF.md against the completed operator actions.

Update the PR title and description to reflect the current state rather than the obsolete 8/8 test count.

## Deferred improvements

Numerical interpolation robustness for extreme floating-point inputs and additional model-descriptor validation may be recorded as future work. They are not required for this merge.

## Stop condition

Once the above corrections are complete and CI is green, recommend MERGE.

Do not require another comprehensive editorial review.

Do not introduce additional theoretical conjectures, experimental workloads, or research objectives in this PR.

The next milestone is publication of the introductory essay and initiation of empirical research.

