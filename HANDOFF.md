# Hand-off note

Durable state for stopping and restarting work on this repo. Update this file
whenever a work item changes state; delete it when the branch is merged.

Last updated: 2026-12-05 by newt-agent (claude-fable-5-1); requirements pin by pi.

## Status at a glance

Every item of the first external review is addressed on this branch, and
`REVIEW.md` has been **emptied** (`b343c5d`) so the operator can generate
round two in place. When the new review lands, handle it as before: commit it
for record, then one commit per item, verifying ledger rows against primary
sources before editing them. The first round's text survives in history at
`a1cf23c`.

Handed off to the next session / operator:

1. **Figures — DONE.** `figures/` regenerated at `dc33b52` after `fe42b17`
   changed the generator (Fig 1 BQP⊆QCMA edge, Fig 4 via
   `sustained_crossover`, Figs 3–6 "ILLUSTRATIVE MODEL" stamp). In this repo's
   `.venv` numpy/matplotlib/pytest are present, so it ran here (not just on the
   operator's machine): `python -m pytest` = **30 passed** across
   `test_claims`, `test_citations`, `test_crossover`, `test_figures`, and
   `QUBITLESS_REQUIRE_DEPS=1` (CI mode) also passes. The ledger (Claims.md)
   needs no edit for figure regen — no article claim changed.
2. `huang2026advice` author list unconfirmed (see Remaining #3).

## Where things are

- **Branch:** `fix/figure-prose-adversarial-index` — all audit work lives here.
  Keep it local; the operator merges to `main` themself. `main` refuses native
  commits in the agent's environment.
- **Tree:** clean at `HEAD` (see git log). `.scratch/` is untracked session scratch and
  can be ignored.
- **Commit cadence:** one commit per item / per section. No batching.
- **Tests:** `python3 tests/test_claims.py` and `tests/test_citations.py`
  pass in the sandbox (stdlib-only). `requirements.txt` is a real pin as of
  `10f5984`; `python -m pytest` on the operator's machine is the check for
  `test_crossover.py` and `test_figures.py`, which the sandbox cannot run.

## Done on this branch (newest first)

| Commit | What |
|---|---|
| `dc33b52` | Regenerate all figures after `fe42b17` generator change; 30 tests pass (incl. test_crossover/test_figures) in `.venv`, CI mode (QUBITLESS_REQUIRE_DEPS=1) passes |
| `36a0000` | REVIEW #6: BHNZ QMA/QCMA classical-oracle separation is **STOC 2026** (doi verified via arXiv page), no longer a preprint; arXiv:2602.09385 code-based reproof added as corroborating preprint; C12, bib (`bostanci2026qcma`, `huang2026advice`), §3, §7, adversarial index updated. `research/*.md` still say "2025 preprint" — historical helper notes, left as-is |
| `6dcabd3` | REVIEW #8: banner keeps the shorthand; "— the shorthand, not the claim" added in the article header comment and README |
| `b2dbbd8` `f830598` `2785122` `fe24ea0` `edfbded` `6c11bb3` `8d54c84` | REVIEW #7, one per topic: non-Clifford necessary-not-sufficient; matchgate assumptions; PEPS representation ≠ contraction (**new C29**, Schuch–Wolf–Verstraete–Cirac PRL 2007, #P-complete); AKS removed randomness not hardness (§6 and §7); sampling ≠ decision hardness; EC overhead polylog not constant; factoring has no classical lower bound |
| `b709980` `4b75ca8` `3199618` | REVIEW #1 implication audit: §5 "different classes" → "different growth rates", best-known ≠ lower bound, no reliance on P≠BQP; §7 Raz–Tal no longer locates the obstacle, moat steelman no longer derives n* from P≠BQP; §8 step 9 keeps four claim-kinds apart |
| `edbd4db` | REVIEW #3: §3 QCMA needs a verifier-usable certificate, not merely a succinct description |
| `faebb99` | REVIEW #11 (partial): `.python-version` 3.13, `requires-python>=3.13`, `.github/workflows/tests.yml`, `tests/conftest.py` — `QUBITLESS_REQUIRE_DEPS=1` makes missing deps fail instead of skip |
| `e0302ad` | REVIEW #5: `tests/test_citations.py` — article↔ledger↔bib integrity (stdlib-only) |
| `fe42b17` | REVIEW #10: Fig1 BQP⊆QCMA edge; Fig4 uses `sustained_crossover` and raises rather than faking n*; Figs 3–6 stamped "ILLUSTRATIVE MODEL". **Figures NOT regenerated** — run `python src/figures.py` |
| `ba2e817` | REVIEW #9: `src/crossover.py` (pure cost models, first/sustained crossover, validation) + `tests/test_crossover.py`. **Not run** in the sandbox (no numpy) |
| `83c3e75` | REVIEW #4: §6 Figure 6 prose describes the implemented `R_C(n,h)=n³/h`; structural quantumness is the named missing axis |
| `6138ed1` | REVIEW #2: C28 (PromiseP=PromiseBQP ⟹ NP=QCMA, proof sketch); C3 note no longer contradicts §3; [C28] cited in §3; README 28/26 |
| `a1cf23c` | `REVIEW.md` (external ChatGPT review) committed for record |
| `a20df30` | C21: factoring-decision ∈ NP∩coNP attributed to Brassard 1979 (NP∩coNP) and Pratt 1975 (primality certificates); bib entries added |
| `4ed7cf2` | `drafts/` → `archive/`; empty `data/` and `notebooks/` dropped; README and pyproject follow the tree |
| `f142ab7` | README Status line: 25/27 ledger rows cited, C15/C27 unused, figures rendered, §6–§7 flow pass done |
| `0ec44f2` `782e1ce` `c357e17` | §6/§7 flow pass after the citation batch (recsys reorder, Nature's-own-problems split, reflow) |
| `00d1f6e` | C15 and C27 marked `verified, unused` in CLAIMS.md |
| `3502060` … `161574e` | Ten citation commits: C16–C20, C22–C26 wired into §6/§7, one per row |
| `47554e2` | Audit batch: §5 prose matched to `figures.py` constants; `ADVERSARIAL_REVIEW.md` index; `Bibkey` column on CLAIMS.md; C3 retirement noted; README regenerate-figures section; `requirements.txt`; `src/__init__.py`; `tests/test_figures.py` |

## Voice pass §1–§5, §8–§9 — done

Applied as five commits, one per section (`26f3440` §2, `637737a` §3,
`f729d7b` §5, `d44c4f4` §8, `ab10f10` §9). §1 and §4 needed nothing. The
README Status line no longer lists anything open on the writing side.

## Remaining

| # | Item | Owner |
|---|---|---|
| ~~1~~ | `python src/figures.py` + `python -m pytest` — **done** (`dc33b52`, 30 passed incl. CI mode). Figures regenerated, no ledger change needed. |
| 2 | Second review round: operator writes it into the now-empty `REVIEW.md`; next session commits it for record, then one commit per item | operator writes it; next session works it |
| ~~3~~ | `huang2026advice` author list — **done** (`b0...`). Confirmed via the arXiv API: arXiv:2602.09385v2 is *Separating Quantum and Classical Advice with Good Codes*, authors **Bostanci, Huang & Vaikuntanathan**. Bib + C12 source updated; 30 tests still pass. |
| 4 | Merge branch into local `main` — PR [#1](https://github.com/hartsock/qubitless/pull/1) | operator |
| 5 | Delete this file once merged | operator |

Closed: `requirements.txt` pinned (`10f5984`); all first-round `REVIEW.md`
items 1–10 and the actionable part of 11 (see commit table); `REVIEW.md`
emptied (`b343c5d`); figures regenerated and full suite green (`dc33b52`).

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
