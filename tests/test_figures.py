"""Artifact tests for the figure generator (REVIEW round two, R2-05).

Strategy (documented, deterministic):

* The generator is run once per session into a temp directory with the same
  rcParams as a real run (``svg.fonttype = none`` keeps text as text).
* **Normalized SVG comparison.** Each committed ``figures/svg/*.svg`` is
  compared byte-for-byte with the freshly generated one *after* stripping the
  only run-dependent content matplotlib writes: the ``<metadata>`` block
  (``dc:date``, creator version) and surrounding whitespace. Any other change —
  a different plot, stale constants, an unrelated image dropped in with the
  right filename — fails the test. On macOS, Figure 6's inline PNGs can use
  different compression. Compare their decoded RGBA pixels at full precision
  while retaining the same comparison of the surrounding vector content.
* **Label check.** Figures 3–6 must each carry the illustrative-model stamp as
  a literal ``<text>`` node in both the generated and the committed SVG;
  Figures 1, 2 and 7 must not (they are diagrams, not models).

Skipped when numpy/matplotlib are absent unless ``QUBITLESS_REQUIRE_DEPS=1``,
in which case the missing dependency is a hard failure (see conftest.py).
"""
import base64
import hashlib
import importlib.util
import io
import pathlib
import re
import sys

import pytest

from conftest import require_or_skip

np = require_or_skip("numpy")
mpl = require_or_skip("matplotlib")
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
GENERATOR = ROOT / "src" / "figures.py"
COMMITTED_SVG = ROOT / "figures" / "svg"
COMMITTED_PNG = ROOT / "figures" / "png"

FIGURES = [
    "fig1_complexity_landscape",
    "fig2_three_levels",
    "fig3_equal_class_unequal_cost",
    "fig4_crossover",
    "fig5_grover",
    "fig6_phase_diagram",
    "fig7_pipeline",
]
SYNTHETIC = {"fig3_equal_class_unequal_cost", "fig4_crossover",
             "fig5_grover", "fig6_phase_diagram"}
STAMP = "ILLUSTRATIVE MODEL"

_METADATA = re.compile(r"<metadata>.*?</metadata>", re.DOTALL)
_WS = re.compile(r">\s+<")


def normalize_svg(text: str) -> str:
    """Drop run-dependent metadata and inter-tag whitespace; keep everything
    else (paths, coordinates, text nodes) verbatim."""
    text = _METADATA.sub("", text)
    text = _WS.sub("><", text)
    return text.strip()


def normalize_inline_pngs(svg: str) -> str:
    """Canonicalize only Matplotlib's inline PNG payload and its derived ID."""
    pattern = r'(<image xlink:href="data:image/png;base64,\s*)([^"]+)(" id=")image[0-9a-f]{10}(")'

    def pixel_signature(match):
        png = base64.b64decode(match[2], validate=True)
        with Image.open(io.BytesIO(png)) as raster:
            assert raster.format == "PNG" and raster.mode == "RGBA"
            digest = hashlib.sha256(raster.tobytes()).hexdigest()
            signature = f"{raster.width}x{raster.height}-{digest}"
        return f"{match[1]}{signature}{match[3]}image{digest}{match[4]}"

    return re.sub(pattern, pixel_signature, svg)


def load_generator():
    spec = importlib.util.spec_from_file_location("qubitless_figures", GENERATOR)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def generated(tmp_path_factory):
    """Run the generator once into a temp dir; return (svg_dir, png_dir)."""
    out = tmp_path_factory.mktemp("figures")
    svg, png = out / "svg", out / "png"
    svg.mkdir()
    png.mkdir()
    mod = load_generator()
    mod.SVG, mod.PNG = svg, png
    mod.main()
    return svg, png


def test_generator_writes_every_figure(generated):
    svg, png = generated
    assert sorted(p.stem for p in svg.glob("*.svg")) == sorted(FIGURES)
    assert sorted(p.stem for p in png.glob("*.png")) == sorted(FIGURES)


def test_no_extra_or_missing_committed_files(generated):
    svg, _ = generated
    assert {p.stem for p in COMMITTED_SVG.glob("*.svg")} == {p.stem for p in svg.glob("*.svg")}
    assert {p.stem for p in COMMITTED_PNG.glob("*.png")} == set(FIGURES)


@pytest.mark.parametrize("name", FIGURES)
def test_committed_svg_matches_generator_content(generated, name):
    """Fails if a committed figure is stale relative to the generator, or has
    been replaced by an unrelated image with the same filename."""
    svg, _ = generated
    fresh = normalize_svg((svg / f"{name}.svg").read_text(encoding="utf-8"))
    committed = normalize_svg((COMMITTED_SVG / f"{name}.svg").read_text(encoding="utf-8"))
    if sys.platform == "darwin" and name == "fig6_phase_diagram":
        committed, fresh = normalize_inline_pngs(committed), normalize_inline_pngs(fresh)
    assert committed == fresh, (
        f"{name}.svg differs from generator output — regenerate with "
        f"`python src/figures.py` and commit, or revert the stray file")


@pytest.mark.parametrize("name", FIGURES)
def test_committed_png_is_a_png(name):
    head = (COMMITTED_PNG / f"{name}.png").read_bytes()[:8]
    assert head == b"\x89PNG\r\n\x1a\n", f"{name}.png is not a PNG"


@pytest.mark.parametrize("name", sorted(SYNTHETIC))
def test_synthetic_figures_carry_visible_stamp(generated, name):
    """Figures 3–6 must render the illustrative-model label as real text, in
    both the fresh and the committed SVG."""
    svg, _ = generated
    for label, path in (("generated", svg / f"{name}.svg"),
                        ("committed", COMMITTED_SVG / f"{name}.svg")):
        text = path.read_text(encoding="utf-8")
        assert STAMP in text, f"{label} {name}.svg lacks the '{STAMP}' stamp"
        # must be a text node, not merely a comment or metadata
        assert re.search(r"<text[^>]*>[^<]*" + re.escape(STAMP), text), \
            f"{label} {name}.svg: stamp is not a <text> node"


@pytest.mark.parametrize("name", sorted(set(FIGURES) - SYNTHETIC))
def test_diagram_figures_have_no_stamp(generated, name):
    svg, _ = generated
    assert STAMP not in (svg / f"{name}.svg").read_text(encoding="utf-8")


def test_normalizer_only_strips_metadata():
    a = "<svg><metadata><dc:date>2026-01-01</dc:date></metadata>\n <g>\n  <text>x</text>\n </g></svg>"
    b = "<svg><metadata><dc:date>2030-12-31</dc:date></metadata><g><text>x</text></g></svg>"
    c = "<svg><g><text>y</text></g></svg>"
    assert normalize_svg(a) == normalize_svg(b)
    assert normalize_svg(a) != normalize_svg(c)


def test_inline_png_comparison_preserves_pixels_and_geometry():
    def svg(color, compression, image_id):
        buffer = io.BytesIO()
        Image.new("RGBA", (4, 4), color).save(buffer, format="PNG", compress_level=compression)
        payload = base64.b64encode(buffer.getvalue()).decode("ascii")
        return f'<image xlink:href="data:image/png;base64,{payload}" id="image{image_id}" x="2"/>'

    original = svg("red", 0, "aaaaaaaaaa")
    repacked = svg("red", 9, "bbbbbbbbbb")
    assert original != repacked
    assert normalize_inline_pngs(original) == normalize_inline_pngs(repacked)
    assert normalize_inline_pngs(original) != normalize_inline_pngs(svg("blue", 0, "cccccccccc"))
    assert normalize_inline_pngs(original) != normalize_inline_pngs(original.replace('x="2"', 'x="3"'))
