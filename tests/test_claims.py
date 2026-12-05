"""Cross-check CLAIMS.md against REFERENCES.bib.

Every `Bibkey` cited in the claims ledger must exist in the bibliography, and
every bibliography entry must be cited by at least one ledger row. Both are
plain-text parses — no bibtex dependency — so this runs anywhere.
"""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
CLAIMS = ROOT / "CLAIMS.md"
BIB = ROOT / "REFERENCES.bib"

ROW = re.compile(r"^\| (C\d+a?) \|(.*)\|\s*$")
BIBENTRY = re.compile(r"^@\w+\{([^,\s]+)\s*,", re.M)


def ledger_rows():
    rows = {}
    for line in CLAIMS.read_text(encoding="utf-8").splitlines():
        m = ROW.match(line)
        if m:
            cells = [c.strip() for c in m.group(2).split("|")]
            rows[m.group(1)] = cells
    return rows


def ledger_bibkeys():
    cited = {}
    for cid, cells in ledger_rows().items():
        keys = cells[-1]
        if keys in ("", "—", "-"):
            continue
        for k in re.split(r"[;,]\s*", keys):
            cited.setdefault(k.strip(), []).append(cid)
    return cited


def bib_keys():
    return set(BIBENTRY.findall(BIB.read_text(encoding="utf-8")))


class TestClaimsLedger(unittest.TestCase):
    def test_ledger_has_rows(self):
        rows = ledger_rows()
        assert len(rows) >= 27, f"expected >=27 ledger rows, found {len(rows)}"

    def test_every_row_has_bibkey_cell(self):
        header_cols = None
        for line in CLAIMS.read_text(encoding="utf-8").splitlines():
            if line.startswith("| ID | Claim |"):
                header_cols = [c.strip() for c in line.strip("|").split("|")]
                break
        assert header_cols and header_cols[-1] == "Bibkey"
        for cid, cells in ledger_rows().items():
            assert len(cells) == len(header_cols) - 1, f"{cid}: {len(cells)+1} cols, expected {len(header_cols)}"
            assert cells[-1], f"{cid}: empty Bibkey cell (use — for 'no bib entry')"

    def test_cited_keys_exist_in_bib(self):
        missing = {k: v for k, v in ledger_bibkeys().items() if k not in bib_keys()}
        assert not missing, f"ledger cites keys absent from REFERENCES.bib: {missing}"

    def test_no_orphan_bib_entries(self):
        orphans = bib_keys() - set(ledger_bibkeys())
        assert not orphans, f"REFERENCES.bib entries cited by no ledger row: {sorted(orphans)}"

    def test_c3_is_retired_and_documented(self):
        rows = ledger_rows()
        assert "C3" not in rows
        assert "C3" in CLAIMS.read_text(encoding="utf-8").split("## Verified")[0], (
            "C3 is absent from the table but its retirement is not explained in the preamble"
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
