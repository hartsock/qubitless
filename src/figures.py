#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Reproducible figures for the qubitless essay.

Run:  python src/figures.py   (writes figures/svg/*.svg and figures/png/*.png)

Figures 3-6 use synthetic, illustrative parameters — they show shapes and
regimes, not measured data, and every such figure says so in its title. Figures
1, 2, 7 are schematic diagrams. Nothing here is a measurement.
"""
from __future__ import annotations
import pathlib
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from crossover import (  # noqa: E402
    advantage_changes,
    asymptotic_quantum_advantage,
    exponential_cost,
    polynomial_cost,
    sustained_quantum_advantage,
)

ROOT = pathlib.Path(__file__).resolve().parent.parent
SVG = ROOT / "figures" / "svg"
PNG = ROOT / "figures" / "png"
for d in (SVG, PNG):
    d.mkdir(parents=True, exist_ok=True)

# A small, color-blind-safe palette that reads on a white page.
C = {
    "classical": "#1f6feb",   # blue   — classical / GPU
    "quantum":   "#d1495b",   # red    — quantum / QC
    "neutral":   "#5a6472",   # slate  — axes, proven edges
    "open":      "#b07d00",   # amber  — conjectural / open
    "fill":      "#eef2f7",
    "fill2":     "#fbeef0",
}
plt.rcParams.update({
    "figure.dpi": 120,
    "font.size": 11,
    "font.family": "DejaVu Sans",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titlesize": 12,
    "svg.fonttype": "none",
    # Stable element IDs across independent Python processes.
    "svg.hashsalt": "qubitless-v1",
})


def save(fig, name: str, synthetic: bool = False) -> None:
    if synthetic:
        # Visible, per-figure label: this is an illustrative model, not data.
        fig.text(0.99, 0.01, "ILLUSTRATIVE MODEL — synthetic parameters, not measured data",
                 ha="right", va="bottom", fontsize=7.5, color="#777", style="italic")
    fig.savefig(SVG / f"{name}.svg", bbox_inches="tight")
    fig.savefig(PNG / f"{name}.png", bbox_inches="tight", dpi=200)
    plt.close(fig)
    print("wrote", name)


def _box(ax, xy, w, h, text, fc, ec, fs=10, tc="#111"):
    ax.add_patch(FancyBboxPatch(
        (xy[0] - w / 2, xy[1] - h / 2), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.06",
        linewidth=1.4, edgecolor=ec, facecolor=fc, zorder=2))
    ax.text(xy[0], xy[1], text, ha="center", va="center",
            fontsize=fs, color=tc, zorder=3, wrap=True)


def _arrow(ax, a, b, style="-|>", color=None, ls="-", lw=1.4, rad=0.0):
    ax.add_patch(FancyArrowPatch(
        a, b, arrowstyle=style, mutation_scale=14,
        linewidth=lw, color=color or C["neutral"], linestyle=ls,
        connectionstyle=f"arc3,rad={rad}", zorder=1,
        shrinkA=14, shrinkB=14))


# ── Figure 1 — complexity landscape ──────────────────────────────────────────
def fig1():
    fig, ax = plt.subplots(figsize=(7.6, 6.2))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    # positions (x, y); higher y = larger class
    pos = {
        "P": (3.0, 0.8), "BPP": (3.0, 2.4),
        "BQP": (4.6, 4.2), "NP": (1.6, 4.2),
        "MA": (1.6, 5.6), "QCMA": (3.1, 6.8),
        "QMA": (4.6, 8.0), "PSPACE": (3.3, 9.2),
    }
    # witness colouring: none(classical compute) / classical witness / quantum witness
    col = {"P": C["classical"], "BPP": C["classical"], "NP": C["classical"],
           "MA": C["classical"], "QCMA": C["open"], "QMA": C["quantum"],
           "BQP": C["quantum"], "PSPACE": C["neutral"]}
    # proven containments (solid)
    proven = [("P", "BPP"), ("BPP", "BQP"), ("P", "NP"), ("NP", "MA"),
              ("MA", "QCMA"), ("QCMA", "QMA"), ("BQP", "QCMA"), ("BQP", "QMA"),
              ("QMA", "PSPACE"), ("BQP", "PSPACE"), ("BPP", "MA")]
    for a, b in proven:
        _arrow(ax, pos[a], pos[b], color=C["neutral"], lw=1.5)
    # the headline open relation: BQP vs NP — incomparable, unknown (dashed, amber)
    _arrow(ax, pos["NP"], pos["BQP"], color=C["open"], ls=(0, (4, 3)),
           style="-", lw=1.6, rad=0.25)
    ax.text(3.05, 4.5, "?", color=C["open"], fontsize=15, fontweight="bold")
    for k, p in pos.items():
        _box(ax, p, 1.25, 0.82, k, "white", col[k], fs=10.5)
    # legend
    import matplotlib.lines as ml
    import matplotlib.patches as mp
    handles = [
        ml.Line2D([], [], color=C["neutral"], lw=1.6, label="proven containment (⊆)"),
        ml.Line2D([], [], color=C["open"], lw=1.6, ls=(0, (4, 3)),
                  label="open / incomparable (BQP vs NP)"),
        mp.Patch(fc="white", ec=C["classical"], label="classical compute / classical witness"),
        mp.Patch(fc="white", ec=C["open"], label="classical witness, quantum verifier (QCMA)"),
        mp.Patch(fc="white", ec=C["quantum"], label="quantum (BQP) / quantum witness (QMA)"),
    ]
    ax.legend(handles=handles, loc="lower right", fontsize=8.2,
              frameon=True, facecolor="white", edgecolor="#d0d0d0",
              bbox_to_anchor=(1.0, 0.0))
    ax.set_title("Figure 1 — The complexity landscape: arrows are containment, "
                 "upward is larger\n(schematic; equalities among these are open)",
                 fontsize=11)
    save(fig, "fig1_complexity_landscape")


# ── Figure 2 — three levels of equivalence ───────────────────────────────────
def fig2():
    fig, ax = plt.subplots(figsize=(8.8, 4.6))
    ax.set_xlim(0, 11.0); ax.set_ylim(0, 7.2); ax.axis("off")
    rows = [
        (5.9, "Level I — Computability", "Classical can simulate quantum.",
         "ESTABLISHED", C["classical"], C["fill"]),
        (3.6, "Level II — Tractability  (P = BQP ?)",
         "Same polynomial-time decision power?", "OPEN", C["open"], "#fbf3e0"),
        (1.3, "Level III — Practical sufficiency  (GPU ≈ QC ?)",
         "Is classical hardware good enough to not wait?", "TESTABLE",
         C["quantum"], C["fill2"]),
    ]
    for y, title, sub, tag, ec, fc in rows:
        _box(ax, (4.3, y), 7.4, 1.8, "", fc, ec)
        ax.text(1.0, y + 0.42, title, fontsize=12, fontweight="bold",
                color="#111", va="center")
        ax.text(1.0, y - 0.32, sub, fontsize=10, color="#333", va="center")
        ax.text(8.55, y, tag, fontsize=9.5, fontweight="bold", color=ec,
                ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=ec))
    ax.annotate("", xy=(9.85, 1.6), xytext=(9.85, 3.6),
                arrowprops=dict(arrowstyle="-|>", color=C["neutral"], lw=1.6))
    ax.text(10.25, 2.6, "does not\nrequire", fontsize=9, color=C["neutral"],
            ha="left", va="center")
    ax.set_title("Figure 2 — Three levels of equivalence — and Level III does not "
                 "wait on Level II", fontsize=11)
    save(fig, "fig2_three_levels")


# ── Figure 3 — equal class, unequal practical cost ───────────────────────────
def fig3():
    n = np.linspace(2, 1000, 600)
    a_qc, a_gpu = 1.0, 1.0          # illustrative constants
    t_qc = a_qc * n ** 2
    t_gpu = a_gpu * n ** 5
    fig, ax = plt.subplots(figsize=(7.2, 5.0))
    ax.loglog(n, t_qc, color=C["quantum"], lw=2.2, label=r"$T_{QC}(n)=n^{2}$")
    ax.loglog(n, t_gpu, color=C["classical"], lw=2.2, label=r"$T_{GPU}(n)=n^{5}$")
    ax.fill_between(n, t_qc, t_gpu, color="#d1495b", alpha=0.06)
    ax.set_xlabel("problem size  n"); ax.set_ylabel("operations (arb. units)")
    ax.legend(frameon=False, loc="upper left")
    ax.text(0.97, 0.06, "both are polynomial — the gap is a factor $n^{3}$",
            transform=ax.transAxes, ha="right", fontsize=9.5, color="#444")
    ax.set_title("Figure 3 — Same complexity class, very different practical cost "
                 "(illustrative)", fontsize=11)
    ax.grid(True, which="both", alpha=0.18)
    save(fig, "fig3_equal_class_unequal_cost", synthetic=True)


# ── Figure 4 — different classes, a finite classical-advantage region ─────────
def fig4():
    # The QUANTUM side is polynomial and the CLASSICAL side exponential, so
    # quantum wins asymptotically — yet below the crossover classical is cheaper.
    n = np.linspace(1, 55, 900)
    a, alpha = 0.05, 0.5           # classical exponential (illustrative)
    b, beta = 1.0, 3.0            # quantum polynomial (illustrative)
    t_gpu = exponential_cost(n, a, alpha)
    t_qc = polynomial_cost(n, b, beta)
    # Asymptotic claim comes from the model *form* (exp vs poly), never from
    # the samples; the samples only locate the bracketed crossover.
    if asymptotic_quantum_advantage(("exp", alpha), ("poly", beta)) is not True:
        raise RuntimeError("fig4: model form no longer gives quantum the asymptote")
    sus = sustained_quantum_advantage(n, t_gpu, t_qc)
    changes = advantage_changes(n, t_gpu, t_qc)
    if sus is None or sus.change is None or len(changes) != 1:
        raise RuntimeError("fig4: model constants no longer produce exactly one "
                           "crossover sustained to the end of the sampled domain; "
                           "fix the constants, do not fake n*")
    # n* is the interpolated estimate inside the bracket (n_left, n_right).
    nstar = sus.change.n_estimate
    fig, ax = plt.subplots(figsize=(7.6, 5.0))
    ax.semilogy(n, t_gpu, color=C["classical"], lw=2.2,
                label=r"$T_{GPU}=a\,2^{\alpha n}$ (classical, exponential)")
    ax.semilogy(n, t_qc, color=C["quantum"], lw=2.2,
                label=r"$T_{QC}=b\,n^{\beta}$ (quantum, polynomial)")
    ax.set_xlim(n[0], n[-1])
    ax.axvspan(n[0], nstar, color=C["classical"], alpha=0.07)
    ax.axvspan(nstar, n[-1], color=C["quantum"], alpha=0.07)
    ax.axvline(nstar, color=C["neutral"], ls="--", lw=1.2)
    y0, y1 = ax.get_ylim()
    ax.text(nstar, y1, f" n*≈{nstar:.1f} (interpolated; bracketed in "
            f"[{sus.change.n_left:.1f}, {sus.change.n_right:.1f}])",
            va="top", ha="left", fontsize=8, color=C["neutral"])
    ax.text(n[-1], y0, "quantum cheaper at every sample right of n*;\n"
            "beyond the plotted range only the model form speaks ",
            va="bottom", ha="right", fontsize=7.5, color=C["neutral"],
            style="italic")
    ax.text(nstar * 0.45, y1 / 6, "classical\nadvantage", ha="center",
            fontsize=10, color=C["classical"], fontweight="bold")
    ax.text((nstar + n[-1]) / 2, y1 / 6, "quantum\nadvantage", ha="center",
            fontsize=10, color=C["quantum"], fontweight="bold")
    ax.set_xlabel("problem size  n"); ax.set_ylabel("cost (arb. units, log)")
    ax.legend(frameon=True, facecolor="white", edgecolor="#d0d0d0",
              loc="center right", fontsize=9)
    ax.set_title("Figure 4 — Even with an eventual quantum win, the classical "
                 "region below n* can be large (illustrative)", fontsize=11)
    save(fig, "fig4_crossover", synthetic=True)


# ── Figure 5 — Grover vs classical unstructured search ───────────────────────
def fig5():
    n = np.arange(1, 81)
    classical = 2.0 ** n
    grover = 2.0 ** (n / 2)
    fig, ax = plt.subplots(figsize=(7.2, 5.0))
    ax.semilogy(n, classical, color=C["classical"], lw=2.2,
                label=r"classical  $O(2^{n})$")
    ax.semilogy(n, grover, color=C["quantum"], lw=2.2,
                label=r"Grover  $O(2^{n/2})$")
    ax.set_xlabel("search space exponent  n  (space size $2^{n}$)")
    ax.set_ylabel("queries (log)")
    ax.legend(frameon=False, loc="upper left")
    ax.text(0.97, 0.06,
            "quadratic speedup halves the exponent — still exponential, not polynomial",
            transform=ax.transAxes, ha="right", fontsize=9.3, color="#444")
    ax.set_title("Figure 5 — Grover is a quadratic speedup, not "
                 "exponential→polynomial", fontsize=11)
    ax.grid(True, which="both", alpha=0.18)
    save(fig, "fig5_grover", synthetic=True)


# ── Figure 6 — computational-sufficiency phase diagram ───────────────────────
# log10(2..9), written out so tick positions involve no libm call.
_LOG10_2_TO_9 = (0.301030, 0.477121, 0.602060, 0.698970,
                 0.778151, 0.845098, 0.903090, 0.954243)


def _decade_axis(axis, decades, minor: bool) -> None:
    """Label a linear axis of log10 values the way a log axis would be."""
    from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator
    decades = list(decades)
    axis.set_major_locator(FixedLocator(decades))
    axis.set_major_formatter(FuncFormatter(
        lambda v, _: rf"$\mathdefault{{10^{{{int(round(v))}}}}}$"))
    axis.set_minor_locator(
        FixedLocator([k + f for k in decades[:-1] for f in _LOG10_2_TO_9])
        if minor else NullLocator())


def fig6():
    # Model: C_GPU = n^p (polynomial), C_QC = overhead * n^q.
    # R_C = C_GPU/C_QC = n^(p-q)/overhead ; here p=5, q=2 -> R_C = n^3/overhead.
    # Drawn in exponent space (linear axes over log10 values, labelled as
    # decades) rather than on log axes. Both np.log10 of the data and the log
    # axis transform add CPU-dependent ulp noise (numpy SIMD dispatch) right on
    # the R_C = 1 contour, which changed the contour path, the inline-label cut
    # and the raster between CI runners. Exponent arithmetic here is exact.
    e_n = np.linspace(0, 3, 400)             # log10 n: log-spaced -> no banding
    e_o = np.linspace(0, 9, 400)             # log10 relative quantum overhead
    E_n, E_o = np.meshgrid(e_n, e_o)
    logR = 3 * E_n - E_o                     # log10 R_C
    fig, ax = plt.subplots(figsize=(7.6, 5.2))
    vmax = np.abs(logR).max()
    pc = ax.pcolormesh(E_n, E_o, logR, cmap="RdBu_r", vmin=-vmax, vmax=vmax,
                       shading="gouraud", rasterized=True)
    cs = ax.contour(E_n, E_o, logR, levels=[0], colors="k", linewidths=1.8)
    # Label near (n, overhead) = (60, 2e5); log10 values written out literally.
    ax.clabel(cs, fmt={0: r"$R_C=1$"}, fontsize=9, manual=[(1.778151, 5.301030)])
    ax.set_xlim(0, 3); ax.set_ylim(0, 9)
    _decade_axis(ax.xaxis, range(0, 4), minor=True)
    _decade_axis(ax.yaxis, range(0, 9, 2), minor=False)
    ax.set_xlabel("problem size  n  (log)")
    ax.set_ylabel("relative quantum overhead  (log)")
    cb = fig.colorbar(pc, ax=ax)
    cb.set_label(r"$\log_{10} R_C$   (blue: classical cheaper · red: quantum cheaper)")
    ax.set_title("Figure 6 — Sufficiency phase diagram: where classical already "
                 "wins (illustrative)", fontsize=11)
    save(fig, "fig6_phase_diagram", synthetic=True)


# ── Figure 7 — the alternative research pipeline ─────────────────────────────
def fig7():
    fig, ax = plt.subplots(figsize=(10.0, 5.2))
    ax.set_xlim(0, 13); ax.set_ylim(0, 6.6); ax.axis("off")
    # hardware-first (top)
    top = ["Quantum\nalgorithm", "Build quantum\nhardware",
           "Wait for\nfault tolerance", "Run"]
    xs = np.linspace(2.2, 11.6, len(top))
    ax.text(0.2, 5.75, "Hardware first", fontsize=10.5, color=C["neutral"],
            ha="left", va="center", fontweight="bold")
    for i, (x, t) in enumerate(zip(xs, top)):
        _box(ax, (x, 4.6), 2.05, 1.05, t, C["fill"], C["neutral"], fs=9)
        if i:
            _arrow(ax, (xs[i - 1], 4.6), (x, 4.6), color=C["neutral"])
    # structure-first (bottom)
    bot = ["Quantum\nalgorithm", "Identify the\nstructure",
           "Classical\nreformulation", "GPU\nimplementation",
           "Benchmark vs\nquantum est.", "Practical\ncrossover"]
    xs2 = np.linspace(2.0, 12.0, len(bot))
    ax.text(0.2, 2.45, "Structure first", fontsize=10.5, color=C["classical"],
            ha="left", va="center", fontweight="bold")
    for i, (x, t) in enumerate(zip(xs2, bot)):
        ec = C["classical"] if 0 < i < 5 else C["quantum"] if i == 5 else C["neutral"]
        _box(ax, (x, 1.3), 1.74, 1.05, t, C["fill"], ec, fs=8.4)
        if i:
            _arrow(ax, (xs2[i - 1], 1.3), (x, 1.3), color=C["classical"])
    ax.set_title("Figure 7 — Two research pipelines: wait for the hardware, or "
                 "look for the missing mathematics", fontsize=11)
    save(fig, "fig7_pipeline")


def main():
    for f in (fig1, fig2, fig3, fig4, fig5, fig6, fig7):
        f()


if __name__ == "__main__":
    main()
