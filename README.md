# qubitless

**Classical Computational Sufficiency** — research and writing behind the essay
*What if we don't need to wait for quantum computers?*

The guiding principle: we do not need to prove quantum computers unnecessary to
investigate whether *waiting* for them is. Model the mechanisms first; let the
outcomes emerge.

## The question

The essay unpacks a deliberately provocative shorthand —

> P = BQP and NP = QCMA ⟹ Classical ≡_poly Quantum ⟹ GPU ≈ QC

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
| `ADVERSARIAL_REVIEW.md` | The steelmanned case *against* classical sufficiency. |
| `REFERENCES.bib` | Verified sources. |
| `notebooks/` | Reproducible figures (Python / NumPy / Matplotlib). |
| `figures/` | Exported SVG and PNG. |
| `data/` | `synthetic/` (illustrative models) and `published/` (cited results). |
| `src/`, `tests/` | Shared figure/model code and its tests. |

## Claims discipline

Nothing enters the essay as fact until it has a row in `CLAIMS.md` with a kind
and, for theorems and empirical results, a primary source. Synthetic figures are
labelled synthetic in the caption and the ledger. Measured results are never
presented as illustrative models, nor the reverse.

## Status

Full draft. All nine sections are written (~5.9k words). `research/` holds three
source notes drafted by a kimi-k3 helper swarm (no web access); every citation
they flagged as uncertain has since been checked by the shepherd against a
primary source and recorded in `CLAIMS.md` (27 verified rows), which is
authoritative. Every claim used in the article cites a verified `CLAIMS.md` row.
Still open: the figures, and an editorial read-through for voice.
