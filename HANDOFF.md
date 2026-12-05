# Hand-off note

Durable state for stopping and restarting work on this repo. Update this file
whenever a work item changes state; delete it when the branch is merged.

Last updated: 2026-12-05 by newt-agent (claude-fable-5-1).

## Where things are

- **Branch:** `fix/figure-prose-adversarial-index` — all audit work lives here.
  Keep it local; the operator merges to `main` themself. `main` refuses native
  commits in the agent's environment.
- **Tree:** clean at `a20df30`. `.scratch/` is untracked session scratch and
  can be ignored.
- **Commit cadence:** one commit per item / per section. No batching.
- **Tests:** `python3 tests/test_claims.py` passes (bibkey orphan check,
  ledger structure). `tests/test_figures.py` is **unverified** — the agent's
  sandbox cannot build a venv. Operator runs
  `pip install -r requirements.txt && python -m pytest tests/`, then
  `pip freeze > requirements.txt` to turn the dependency floors into a pin.

## Done on this branch (newest first)

| Commit | What |
|---|---|
| `a20df30` | C21: factoring-decision ∈ NP∩coNP attributed to Brassard 1979 (NP∩coNP) and Pratt 1975 (primality certificates); bib entries added |
| `4ed7cf2` | `drafts/` → `archive/`; empty `data/` and `notebooks/` dropped; README and pyproject follow the tree |
| `f142ab7` | README Status line: 25/27 ledger rows cited, C15/C27 unused, figures rendered, §6–§7 flow pass done |
| `0ec44f2` `782e1ce` `c357e17` | §6/§7 flow pass after the citation batch (recsys reorder, Nature's-own-problems split, reflow) |
| `00d1f6e` | C15 and C27 marked `verified, unused` in CLAIMS.md |
| `3502060` … `161574e` | Ten citation commits: C16–C20, C22–C26 wired into §6/§7, one per row |
| `47554e2` | Audit batch: §5 prose matched to `figures.py` constants; `ADVERSARIAL_REVIEW.md` index; `Bibkey` column on CLAIMS.md; C3 retirement noted; README regenerate-figures section; `requirements.txt`; `src/__init__.py`; `tests/test_figures.py` |

## Pending: voice pass §1–§5, §8–§9 — awaiting operator decision

The agent read §1–§5 and §8–§9 and proposed six edits, **A–F**, covering §2,
§3, §5, §8 and §9 (§1 and §4 needed nothing). None are applied. The
proposal text was only in conversation and is not preserved here; on restart,
**re-read those sections and re-propose**, then apply only what the operator
approves, one commit per section.

Rules carried over from the operator:
- Propose as diffs; do not edit the article until a proposal is approved.
- One commit per section.
- When the pass is complete, update the README Status "still open" sentence
  (currently: voice in §1–§5, §8–§9) and remove it if nothing remains.

## Remaining after the voice pass

| # | Item | Owner |
|---|---|---|
| 1 | Run `tests/test_figures.py`, pin `requirements.txt` | operator |
| 2 | Merge branch into local `main` | operator |
| 3 | Delete this file once merged | operator |

## Conventions worth knowing

- `CLAIMS.md` is authoritative. Every article claim cites a `[Cnn]` row; every
  row has a `Bibkey` matching `REFERENCES.bib`. `tests/test_claims.py` enforces
  the bib link; keep it green.
- Status values in the ledger: `verified`, `verified, unused`, `retired`
  (see preamble for C3).
- Figures: `python3 src/figures.py` regenerates all 7 SVG+PNG into `figures/`.
  Synthetic figures are labelled synthetic in caption and ledger.
- Article section map: §5 holds the Figure 3/4 worked examples (constants must
  match `figures.py`); §6 is the pattern/dequantization section; §7 is the
  steelman with seven objections, indexed in `ADVERSARIAL_REVIEW.md`.
