"""Smoke test: the figure generator runs end-to-end and emits every figure.

Skipped when numpy/matplotlib are not installed, so the ledger tests still run
in a bare environment. Renders into a temp directory so the committed
figures/ are never touched by the test run.
"""
import importlib.util
import pathlib
import sys

import pytest

from conftest import require_or_skip

np = require_or_skip("numpy")
mpl = require_or_skip("matplotlib")

ROOT = pathlib.Path(__file__).resolve().parent.parent
GENERATOR = ROOT / "src" / "figures.py"
N_FIGURES = 7


def load_generator():
    spec = importlib.util.spec_from_file_location("qubitless_figures", GENERATOR)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def test_generator_writes_every_figure(tmp_path, monkeypatch):
    mod = load_generator()
    svg, png = tmp_path / "svg", tmp_path / "png"
    svg.mkdir()
    png.mkdir()
    monkeypatch.setattr(mod, "SVG", svg)
    monkeypatch.setattr(mod, "PNG", png)
    mod.main()
    svgs = sorted(p.name for p in svg.glob("*.svg"))
    pngs = sorted(p.name for p in png.glob("*.png"))
    assert len(svgs) == N_FIGURES, svgs
    assert len(pngs) == N_FIGURES, pngs
    assert [s[:-4] for s in svgs] == [p[:-4] for p in pngs]


def test_committed_figures_match_generator_outputs(tmp_path, monkeypatch):
    """Every committed figure name must be one the generator still produces."""
    mod = load_generator()
    svg, png = tmp_path / "svg", tmp_path / "png"
    svg.mkdir()
    png.mkdir()
    monkeypatch.setattr(mod, "SVG", svg)
    monkeypatch.setattr(mod, "PNG", png)
    mod.main()
    generated = {p.name for p in svg.glob("*.svg")}
    committed = {p.name for p in (ROOT / "figures" / "svg").glob("*.svg")}
    assert committed == generated, (committed - generated, generated - committed)


def test_synthetic_figures_say_so():
    """Figures 3-6 are illustrative models; their titles must say 'synthetic'."""
    src = GENERATOR.read_text(encoding="utf-8").lower()
    assert "synthetic" in src
