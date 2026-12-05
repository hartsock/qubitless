# qubitless

**Classical Computational Sufficiency** — research and writing behind the essay
*What if we don't need to wait for quantum computers?*

The guiding principle: we do not need to prove quantum computers unnecessary to
investigate whether *waiting* for them is. Model the mechanisms first; let the
outcomes emerge.

## The question

The essay unpacks a deliberately provocative shorthand —

> **Author's shorthand — not a derivation:**
> P = BQP and NP = QCMA ⟹ Classical ≡_poly Quantum ⟹ GPU ≈ QC
>
> Stated separately:
> 1. **Conditional complexity result** (conjecture, promise form): *if* PromiseP = PromiseBQP then PromiseNP = QCMA and bounded-error decision computations on classical inputs admit deterministic polynomial-time simulation.
> 2. **Practical sufficiency hypothesis** (engineering, independent): existing classical hardware can deliver the required output within the declared accuracy, deadline and budget for a target fraction of workloads. Section 8 gives the test.
>
> Neither arrow is an implication; 2 can hold if 1 is false.

— into a theoretical conjecture (about polynomial-time equivalence) paired with
an *independent* engineering hypothesis (that existing massively parallel
hardware is already practically sufficient for many problems quantum computing
is expected to help with). It separates three propositions that are easy to
conflate, and insists the third can hold even if the second is false.

## Layout

| Path | Holds |
|---|---|
| `article/` | The essay. Single working draft; the published post on hartsock.github.io is generated from it. |
| `CLAIMS.md` | Claims ledger. Every substantive claim, tagged theorem / conjecture / empirical / synthetic / engineering / interpretation, with a primary source before publication. |
| `RESEARCH.md` | Literature survey and working notes. |
| `ADVERSARIAL_REVIEW.md` | The steelmanned case *against* classical sufficiency — an index of §7's seven objections, with the scope and evidence for each. |
| `REFERENCES.bib` | Verified sources. |
| `src/figures.py` | Reproducible figure generator (Python / NumPy / Matplotlib); see *Regenerating the figures* below. |
| `figures/` | Exported SVG and PNG, one pair per article figure. |
| `tests/` | Smoke test that the figures regenerate; ledger ↔ bibliography cross-check. |
| `archive/` | Superseded section drafts, kept for history; not referenced by the article. |

Synthetic figure parameters live inline in `src/figures.py`; there is no
separate data directory.

## Claims discipline

The claims ledger records the sources for theorems and empirical results and
marks the engineering hypothesis as proposed. Figures 3–6 use illustrative
cost models. Section 8 distinguishes measurements from resource estimates.

## Regenerating the figures

The figures are generated, not drawn. `figures/svg/` and `figures/png/` are
committed so the article renders without a Python toolchain, but any change to
`src/figures.py` should be followed by a regeneration and a re-commit of both
directories.

```sh
uv venv && uv pip install -r requirements.txt
.venv/bin/python src/figures.py  # regenerate the figures locally
QUBITLESS_REQUIRE_DEPS=1 .venv/bin/python -m pytest tests/
```

**Canonical rendering environment.** The committed figures are rendered by the
`full` job in `.github/workflows/tests.yml` (`ubuntu-latest`, Python from
`.python-version`, `requirements.txt`), which uploads them as the
`canonical-figures` artifact. CI checks every normalized SVG byte for byte.
On macOS, Figure 6's two inline PNGs can use different compression. The local
check compares their dimensions and exact RGBA pixels and compares the
surrounding vector content. To publish a generator change, push it,
then copy the artifact into `figures/` and commit it:

```sh
gh run download <run-id> -n canonical-figures -D /tmp/canon
cp /tmp/canon/svg/*.svg figures/svg/ && cp /tmp/canon/png/*.png figures/png/
```

`requirements.txt` pins the generator and test dependencies. The project
metadata in `pyproject.toml` declares dependencies for embedding the code.

## Status

The nine-section essay is a research proposal. Its ledger has 31 source-verified
rows and one proposed engineering hypothesis. C15 and C27 are unused background.
The dependency-required suite contains 64 tests. The lightweight CI job also
runs the five ledger checks and six citation checks with the standard library.
