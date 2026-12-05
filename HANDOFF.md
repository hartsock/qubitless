# Hand-off note

Durable state for stopping and restarting work on this repo. Update this file
whenever a work item changes state; delete it when the branch is merged.

Last updated: 2026-12-05 by newt-agent (claude-fable-5-1); requirements pin by pi; figures + huang author list confirmed by agent (2026-12-05); round-two remediation by newt-agent (2026-12-05); R3-04 final acceptance by Claude Opus 5.5 (2026-12-05).

## Status at a glance

**Final acceptance reached.** The round-three review (`REVIEW.md`, committed
`a27e2b5`) accepted R3-01..R3-03 at `ee175a7` ("APPROVE SOURCE, CONDITIONAL
MERGE"); R3-04, the operator acceptance step, is done. Figures regenerated,
reproducibility verified across processes and CI runners, full suite 60/60
with `QUBITLESS_REQUIRE_DEPS=1`, both CI jobs green on push and
pull_request at `1cbef93`. **Recommendation: MERGE PR #1.**

### Round-three resolution matrix

| Finding | Status | Commit | Evidence |
|---|---|---|---|
| R3-01 Deterministic SVG | Accepted | `7940a04` | `svg.hashsalt = "qubitless-v1"`. Canonical rendering environment documented in README (`c30297a`, `1cbef93`): the CI `full` job, which uploads the `canonical-figures` artifact (`0e9ca8d`). |
| R3-02 SVG in article | Accepted | `5e81f5b` | Article embeds the content-validated SVGs; PNGs are convenience exports. |
| R3-03 Banner bound | Accepted | `ee175a7` | — |
| R3-04 Final acceptance | **Done** | `da19591`..`1cbef93` | See below. |

R3-04 evidence and what it took:

1. **Regenerated** all 14 artifacts with the hashsalt config (`9e71818`), then
   replaced them with canonical CI renders (`635db29`, fig6 again in `89c66e2`).
2. **Suite:** `QUBITLESS_REQUIRE_DEPS=1 python -m pytest` = **60 passed** in CI
   (runs 47567642417 push, 47567646163 pull_request). Required one test-only fix
   (`da19591`): the R2-02 "poly underflow" case `polynomial_cost([1,2], 1e-320, 400)`
   could never underflow (n >= 1 keeps the product >= coeff, a nonzero
   subnormal) and had never run; now uses n < 1. Stray `DBG` prints from
   `e1aac4c` removed.
3. **Reproducibility:** two independent processes with different
   `PYTHONHASHSEED` gave identical normalized SVGs and byte-identical PNGs.
   Across CI runners fig6 initially differed: numpy's SIMD-dispatched `log10`
   (in the data and in the log-axis transform) flipped 31 signs exactly on the
   R_C = 1 contour, changing contour vertices. Fixed in the generator
   (`716563d`, `f33d67a`): fig6 is drawn in exponent space on linear axes
   labelled as decades, with no transcendentals; ticks unchanged, and the R_C = 1
   label now sits inline instead of floating in a gap. Runs 47567533450 and
   47567537919 (different runners) then produced byte-identical SVG and PNG
   for all seven figures. A macOS/arm64 render matches CI for figures 1–5 and 7;
   for fig6 only the two embedded rasters (and their content-derived IDs)
   differ, so the fig6 content test is authoritative in CI only (README).
4. **CI:** had never passed before this round. `actions/checkout@v4` cannot fetch
   from this SHA-256 repository ("couldn't find remote ref"); replaced with a
   sha256 `git init` + fetch of `github.ref`, asserting HEAD == `github.sha`
   (`657a14a`).

### Round-two resolution matrix

| Finding | Status | Commit | Evidence |
|---|---|---|---|
| R2-01 Regenerate & validate artifacts | Resolved (R3-04) | `635db29`, `89c66e2` | `src/figures.py` fig4 changed in `24686e7`; `tests/test_figures.py` (`4c55292`) will **fail** on the committed SVGs until `python src/figures.py` is rerun and the 14 files committed. Then `QUBITLESS_REQUIRE_DEPS=1 python -m pytest` and both CI jobs; record the test count here. **Done in R3-04: 60 passed, both jobs green.** |
| R2-02 Crossover semantics | Resolved | `24686e7` | `src/crossover.py` separates parity (`parity_indices`), bracketed change + interpolated estimate (`advantage_changes` → `AdvantageChange`), first observed advantage, sustained advantage *within the sampled domain* (`sustained_quantum_advantage`), and asymptotic advantage from model form only (`asymptotic_quantum_advantage`). Tangential equality and edge parity are not changes of advantage. Overflow/underflow validated for `polynomial_cost`, `exponential_cost`, `cost_ratio`. `tests/test_crossover.py` covers all seven listed cases. Fig 4 annotates the interpolated `n*` with its bracket; §5 redefines `n*` as the sustained onset with the same caveats; caption/alt text match. |
| R2-03 Promise-class theorem scope | Resolved | `ff15b3e` | C28 and §3 state PromiseP = PromiseBQP ⟹ PromiseNP = QCMA, with the restriction to total languages giving NP = QCMA; the hypothesis simulates a verifier on classical input + classical witness only; arbitrary quantum witnesses need not have usable descriptions but some states (stabilizer, low-bond MPS, short-circuit outputs) do; mechanism-axis collapse restricted to classical witnesses. |
| R2-04 Bibliography | Resolved (prior) | `3c23f3a` | Bostanci, Huang, Vaikuntanathan author list. |
| R2-05 Artifact tests | Resolved (source) / verify on operator machine | `4c55292` | `tests/test_figures.py`: normalized SVG comparison (strip `<metadata>` + inter-tag whitespace, documented in module docstring), fails on stale/unrelated figure; `ILLUSTRATIVE MODEL` must be a `<text>` node in Figs 3–6 (fresh and committed) and absent in 1, 2, 7; PNG header check; normalizer unit test. Citation-integrity tests retained. |
| R2-06 Ledger sync | Resolved | `3f901a9` | C9 (not sufficient), C18 (assumptions + relaxation caveat), C20 (dated snapshot), C22 (dequantization scope) rewritten to match prose; C28 synced in `ff15b3e`; C29 re-read, already correct. CLAIMS.md header now distinguishes human source verification from mechanical structural validation. |
| R2-07 Banner | Resolved | `c52e742` | Article and README render "Author's shorthand — not a derivation" above the formula, then the conditional complexity result and the practical sufficiency hypothesis as two separate numbered items; "neither arrow is an implication". No HTML-comment-only qualification remains. |

Ledger tests (`test_claims.py`, `test_citations.py`): 11/11 pass at `c52e742`
(stdlib shim in sandbox). `test_crossover.py` / `test_figures.py`: syntax-
checked only; **unrun** here (no numpy in the sandbox interpreter).

### Operator checklist before recommending MERGE

Done in R3-04 (see above). Remaining operator actions are only items 4–5 under
*Remaining*: merge PR #1, then delete this file.

## Where things are

- **Branch:** `fix/figure-prose-adversarial-index` — all audit work lives here.
  Keep it local; the operator merges to `main` themself. `main` refuses native
  commits in the agent's environment.
- **Tree:** clean at `HEAD` (see git log); the operator `.venv` is Python 3.15.2,
  CI uses 3.13 per `.python-version`; both pass 60/60 (local fig6 caveat above). `.scratch/` is untracked session scratch and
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
| ~~2~~ | Review rounds two and three — **done**; round three committed `a27e2b5`, final acceptance R3-04 complete. No further review cycle. |
| ~~3~~ | `huang2026advice` author list — **done** (`3c23f3a`). Confirmed via the arXiv API: arXiv:2602.09385v2 is *Separating Quantum and Classical Advice with Good Codes*, authors **Bostanci, Huang & Vaikuntanathan**. Bib + C12 source updated; 30 tests still pass. |
| 4 | Merge branch into local `main` — PR [#1](https://github.com/hartsock/qubitless/pull/1) | operator |
| 5 | Delete this file once merged | operator |

Closed: `requirements.txt` pinned (`10f5984`); all first-round `REVIEW.md`
items 1–10 and the actionable part of 11 (see commit table); `REVIEW.md`
emptied (`b343c5d`); figures regenerated and full suite green (`dc33b52`);
`huang2026advice` author list confirmed (`3c23f3a`).

## Conventions worth knowing

- `CLAIMS.md` is authoritative. Every article claim cites a `[Cnn]` row; every
  row has a `Bibkey` matching `REFERENCES.bib`. `tests/test_claims.py` enforces
  the bib link; keep it green.
- Status values in the ledger: `verified`, `verified, unused`, `retired`
  (see preamble for C3).
- Figures: `python3 src/figures.py` regenerates all 7 SVG+PNG into `figures/`;
  committed copies come from CI's `canonical-figures` artifact (README).
  Synthetic figures are labelled synthetic in caption and ledger.
- Article section map: §5 holds the Figure 3/4 worked examples (constants must
  match `figures.py`); §6 is the pattern/dequantization section; §7 is the
  steelman with seven objections, indexed in `ADVERSARIAL_REVIEW.md`.
