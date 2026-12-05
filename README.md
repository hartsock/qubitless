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

Initial draft. The article's framing is written — the provocative intuition,
the three senses of "more powerful", and the three levels of equivalence with
the cost ratio `R_C` and crossover `n*` (sections 1, 2, 4). Sections 3 and 5–9
are still skeleton. `research/` holds three source notes drafted by a kimi-k3
helper swarm (no web access); `CLAIMS.md` separates the citations the shepherd
has verified against primary sources from the ones still pending or flagged
`UNVERIFIED`. See `CLAIMS.md` for exactly what is and is not yet checked.
