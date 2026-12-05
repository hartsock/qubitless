"""Article ↔ ledger ↔ bibliography citation integrity (REVIEW item 5).

Purely structural: these tests check that IDs and keys line up. They say
nothing about whether the cited research supports the claim — that is the
job of the human verification pass recorded in CLAIMS.md.

Runnable without pytest: ``python3 tests/test_citations.py``.
"""
import pathlib
import re
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
CLAIMS = ROOT / "CLAIMS.md"
BIB = ROOT / "REFERENCES.bib"
ARTICLE = next((ROOT / "article").glob("*.md"))

ROW = re.compile(r"^\| (C\d+a?) \|(.*)\|\s*$")
CITE = re.compile(r"\[(C\d+a?)(?:,\s*(C\d+a?))*\]")
CITE_ID = re.compile(r"C\d+a?")
BIBENTRY = re.compile(r"^@\w+\{([^,\s]+)\s*,", re.M)
RETIRED = {"C3"}


def _strip_html_comments(text: str) -> str:
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def ledger():
    """{id: {"status": str, "bibkeys": set[str]}} in table order (list of ids too)."""
    ids, rows = [], {}
    for line in CLAIMS.read_text().splitlines():
        m = ROW.match(line)
        if not m or m.group(1) == "ID":
            continue
        cells = [c.strip() for c in m.group(2).split("|")]
        # Claim | Kind | Source | Status | Bibkey
        status, bibkey = cells[-2], cells[-1]
        keys = set() if bibkey == "—" else {k.strip() for k in re.split(r"[;,]", bibkey)}
        ids.append(m.group(1))
        rows[m.group(1)] = {"status": status, "bibkeys": keys}
    return ids, rows


def article_citations():
    text = _strip_html_comments(ARTICLE.read_text())
    return Counter(cid for m in CITE.finditer(text) for cid in CITE_ID.findall(m.group(0)))


def bib_keys():
    return BIBENTRY.findall(BIB.read_text())


def test_no_duplicate_claim_ids():
    ids, _ = ledger()
    dupes = [i for i, c in Counter(ids).items() if c > 1]
    assert not dupes, f"duplicate ledger IDs: {dupes}"


def test_no_duplicate_bib_keys():
    dupes = [k for k, c in Counter(bib_keys()).items() if c > 1]
    assert not dupes, f"duplicate bib keys: {dupes}"


def test_every_cited_id_exists():
    _, rows = ledger()
    missing = sorted(set(article_citations()) - set(rows))
    assert not missing, f"article cites IDs not in CLAIMS.md: {missing}"


def test_no_retired_id_is_cited():
    hit = sorted(set(article_citations()) & RETIRED)
    assert not hit, f"article cites retired IDs: {hit}"


def test_used_rows_are_cited_and_unused_rows_are_not():
    _, rows = ledger()
    cited = set(article_citations())
    unused = {i for i, r in rows.items() if "unused" in r["status"]}
    used = set(rows) - unused
    assert not (used - cited), f"rows marked used but never cited: {sorted(used - cited)}"
    assert not (unused & cited), f"rows marked unused but cited: {sorted(unused & cited)}"


def test_every_row_bibkey_resolves():
    _, rows = ledger()
    keys = set(bib_keys())
    bad = {i: sorted(r["bibkeys"] - keys) for i, r in rows.items() if r["bibkeys"] - keys}
    assert not bad, f"ledger bibkeys missing from REFERENCES.bib: {bad}"


if __name__ == "__main__":
    import sys
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    failed = 0
    for fn in fns:
        try:
            fn()
            print("ok  ", fn.__name__)
        except AssertionError as e:
            failed += 1
            print("FAIL", fn.__name__, "-", e)
    sys.exit(1 if failed else 0)
