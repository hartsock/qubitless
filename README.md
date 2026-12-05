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
> 1. **Conditional complexity result** (conjecture, promise form): *if* PromiseP = PromiseBQP then NP = QCMA and quantum computation is classically simulable with polynomial overhead.
> 2. **Practical sufficiency hypothesis** (engineering, independent): existing massively parallel classical hardware is already practically sufficient for many workloads quantum computing is expected to help with.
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
| `ADVERSARIAL_REVIEW.md` | The steelmanned case *against* classical sufficiency — an index of §7's seven objections, each welded to the proposition it attacks (P1/P2/P3). |
| `REFERENCES.bib` | Verified sources. |
| `src/figures.py` | Reproducible figure generator (Python / NumPy / Matplotlib); see *Regenerating the figures* below. |
| `figures/` | Exported SVG and PNG, one pair per article figure. |
| `tests/` | Smoke test that the figures regenerate; ledger ↔ bibliography cross-check. |
| `archive/` | Superseded section drafts, kept for history; not referenced by the article. |

Synthetic figure parameters live inline in `src/figures.py`; there is no
separate data directory.

## Claims discipline

Nothing enters the essay as fact until it has a row in `CLAIMS.md` with a kind
and, for theorems and empirical results, a primary source. Synthetic figures are
labelled synthetic in the caption and the ledger. Measured results are never
presented as illustrative models, nor the reverse.

## Regenerating the figures

The figures are generated, not drawn. `figures/svg/` and `figures/png/` are
committed so the article renders without a Python toolchain, but any change to
`src/figures.py` should be followed by a regeneration and a re-commit of both
directories.

```sh
uv venv && uv pip install -r requirements.txt   # or: pip install -r requirements.txt
python src/figures.py                            # writes figures/{svg,png}/fig*.{svg,png}
python -m pytest tests/                          # smoke-tests the generator; checks CLAIMS.md ↔ REFERENCES.bib
```

**Canonical rendering environment.** The committed figures are rendered by the
`full` job in `.github/workflows/tests.yml` (`ubuntu-latest`, Python from
`.python-version`, `requirements.txt`), which uploads them as the
`canonical-figures` artifact. SVG element IDs are fixed by `svg.hashsalt`;
renders are identical across CI runners, and six of the seven SVGs also match
a macOS render. Figure 6 is drawn in exponent space so its vector content is
platform-independent too, but its two embedded PNG rasters (the gouraud mesh and
the colorbar), and the image IDs derived from them, encode differently on
macOS/arm64. So a local macOS render fails
`test_committed_svg_matches_generator_content[fig6_phase_diagram]`; that check
is authoritative in CI. To publish a generator change, push it,
then copy the artifact into `figures/` and commit it:

```sh
gh run download <run-id> -n canonical-figures -D /tmp/canon
cp /tmp/canon/svg/*.svg figures/svg/ && cp /tmp/canon/png/*.png figures/png/
```

`requirements.txt` holds the dependency floors for the generator and tests
(re-pin exactly with `pip freeze` when regenerating); `pyproject.toml` declares
the loose dependencies for anyone embedding the code.

## Status

Full draft. All nine sections are written (~6.5k words) and all seven figures
are rendered from `src/figures.py`. `research/` holds three source notes
drafted by a kimi-k3 helper swarm (no web access); every citation they flagged
as uncertain has since been checked by the shepherd against a primary source
and recorded in `CLAIMS.md` (29 verified rows, each linked to a
`REFERENCES.bib` key), which is authoritative. The article cites 27 of the 29
rows; C15 and C27 are marked `verified, unused` in the ledger. §6 and §7 have
had a flow pass after the last citation batch, and §1–§5 and §8–§9 an
editorial read-through for voice. Nothing is open on the writing side. The
tests run green: `pip install -r requirements.txt && python -m pytest tests/`
is 8/8, and `requirements.txt` is pinned to the exact toolchain that produced
the committed `figures/`.
