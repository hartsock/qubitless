# SPDX-License-Identifier: MIT
"""Toy cost models and crossover detection for the qubitless figures.

Everything here is a *synthetic, illustrative* model — shapes and regimes, not
measurements. The functions are pure (NumPy only, no plotting) so they can be
unit-tested independently of ``figures.py``.

Conventions
-----------
* ``n`` is a 1-D, strictly increasing array of problem sizes.
* A *cost* array is finite and strictly positive.
* ``diff = classical - quantum``: positive where quantum is cheaper.

Six notions that must not be conflated (REVIEW round two, R2-02)
----------------------------------------------------------------
1. **Exact parity** — ``diff[i] == 0`` at a sampled point. A parity point is
   *not* by itself a change of advantage (it may be tangential).
   → :func:`parity_indices`.
2. **Bracketed crossover** — the cheaper side differs at ``n[i]`` and
   ``n[i+1]``; the true crossover lies *somewhere* in the open interval.
   → :class:`AdvantageChange` with ``kind == "bracket"``.
3. **Interpolated crossover estimate** — a linear-in-``diff`` estimate of
   where, inside the bracket, ``diff`` crosses zero. An estimate, not a sample.
   → ``AdvantageChange.n_estimate``.
4. **First observed quantum advantage** — the smallest sampled ``n`` with
   ``diff > 0``, regardless of what happens afterwards.
   → :func:`first_quantum_advantage`.
5. **Sustained advantage within the observed domain** — the smallest sampled
   ``n`` from which ``diff > 0`` holds for *every remaining sample*. Says
   nothing about ``n`` beyond the last sample.
   → :func:`sustained_quantum_advantage`.
6. **Proven sustained advantage beyond the observed domain** — a statement
   about the *model's functional form* (e.g. exponential vs polynomial), not
   about samples. No function in this module infers it from samples.
   → :func:`asymptotic_quantum_advantage`, which takes model descriptors only.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Context, Decimal, localcontext
from fractions import Fraction
from typing import Literal, Optional

import numpy as np

__all__ = [
    "ModelError",
    "AdvantageChange",
    "SustainedAdvantage",
    "polynomial_cost",
    "exponential_cost",
    "cost_ratio",
    "parity_indices",
    "advantage_changes",
    "first_quantum_advantage",
    "sustained_quantum_advantage",
    "asymptotic_quantum_advantage",
]


class ModelError(ValueError):
    """Raised for invalid model inputs (bad sizes, non-positive coefficients,
    overflow or underflow)."""


# --------------------------------------------------------------------------- #
# Validation
# --------------------------------------------------------------------------- #

def _validate_n(n) -> np.ndarray:
    n = np.asarray(n, dtype=float)
    if n.ndim != 1 or n.size < 2:
        raise ModelError("n must be a 1-D array with at least two samples")
    if not np.all(np.isfinite(n)):
        raise ModelError("n must be finite")
    if not np.all(n[1:] > n[:-1]):
        raise ModelError("n must be strictly increasing")
    return n


def _validate_cost(c, name: str) -> np.ndarray:
    c = np.asarray(c, dtype=float)
    if c.ndim != 1:
        raise ModelError(f"{name} must be 1-D")
    if not np.all(np.isfinite(c)):
        raise ModelError(f"{name} must be finite")
    if not np.all(c > 0):
        raise ModelError(f"{name} must be strictly positive")
    return c


def _validate_triple(n, classical, quantum):
    n = _validate_n(n)
    c = _validate_cost(classical, "classical")
    q = _validate_cost(quantum, "quantum")
    if not (n.shape == c.shape == q.shape):
        raise ModelError("n, classical and quantum must have the same shape")
    return n, c, q


# --------------------------------------------------------------------------- #
# Cost models
# --------------------------------------------------------------------------- #

def polynomial_cost(n, coeff: float, exponent: float) -> np.ndarray:
    """``coeff * n ** exponent``. ``coeff`` must be > 0, ``exponent`` >= 0.

    Raises :class:`ModelError` if the result overflows (mirrors the
    exponential-cost check so both models fail the same way).
    """
    n = _validate_n(n)
    if not (np.isfinite(coeff) and coeff > 0):
        raise ModelError("coeff must be a positive finite number")
    if not (np.isfinite(exponent) and exponent >= 0):
        raise ModelError("exponent must be a non-negative finite number")
    if np.any(n <= 0) and exponent > 0:
        raise ModelError("n must be positive for a polynomial cost")
    with np.errstate(over="ignore", invalid="ignore"):
        out = coeff * n ** exponent
    if not np.all(np.isfinite(out)):
        raise ModelError("polynomial cost overflowed; shrink n, coeff or exponent")
    if not np.all(out > 0):
        raise ModelError("polynomial cost underflowed to zero; raise coeff")
    return out


def exponential_cost(n, coeff: float, rate: float, base: float = 2.0) -> np.ndarray:
    """``coeff * base ** (rate * n)``. ``coeff`` > 0, ``rate`` >= 0, ``base`` > 1."""
    n = _validate_n(n)
    if not (np.isfinite(coeff) and coeff > 0):
        raise ModelError("coeff must be a positive finite number")
    if not (np.isfinite(rate) and rate >= 0):
        raise ModelError("rate must be a non-negative finite number")
    if not (np.isfinite(base) and base > 1):
        raise ModelError("base must be > 1")
    with np.errstate(over="ignore", invalid="ignore"):
        out = coeff * base ** (rate * n)
    if not np.all(np.isfinite(out)):
        raise ModelError("exponential cost overflowed; shrink n or rate")
    if not np.all(out > 0):
        raise ModelError("exponential cost underflowed to zero; raise coeff")
    return out


def cost_ratio(classical, quantum) -> np.ndarray:
    """``R_C = classical / quantum``. > 1 means quantum is cheaper.

    Raises :class:`ModelError` if the ratio overflows to ``inf`` or
    underflows to ``0`` — a ratio of exactly zero would silently read as
    "classical infinitely cheaper", which no finite model justifies.
    """
    c = _validate_cost(classical, "classical")
    q = _validate_cost(quantum, "quantum")
    if c.shape != q.shape:
        raise ModelError("classical and quantum must have the same shape")
    with np.errstate(over="ignore", under="ignore", divide="ignore"):
        r = c / q
    if not np.all(np.isfinite(r)):
        raise ModelError("cost ratio overflowed; rescale the models")
    if not np.all(r > 0):
        raise ModelError("cost ratio underflowed to zero; rescale the models")
    return r


# --------------------------------------------------------------------------- #
# Crossover semantics
# --------------------------------------------------------------------------- #

@dataclass(frozen=True)
class AdvantageChange:
    """One change of the cheaper side between consecutive samples.

    ``kind``
        ``"bracket"`` — the sign of ``diff`` differs at ``left_index`` and
        ``right_index = left_index + 1``; the crossover is somewhere strictly
        between ``n_left`` and ``n_right``.
        ``"parity"`` — ``diff == 0`` on the sampled run
        ``left_index .. right_index`` inclusive, with opposite signs on either
        side of the run. The crossover is at every sampled point of the run
        (the model is exactly indifferent there).
    ``n_estimate``
        For ``"bracket"``: linear-in-``diff`` interpolation inside the open
        interval, rounded to the nearest float (possibly an endpoint).
        For ``"parity"``: ``n_left`` (exact, no interpolation).
    ``to_quantum``
        ``True`` if quantum becomes the cheaper side across this change.
    """
    kind: Literal["bracket", "parity"]
    left_index: int
    right_index: int
    n_left: float
    n_right: float
    n_estimate: float
    to_quantum: bool


@dataclass(frozen=True)
class SustainedAdvantage:
    """Quantum is cheaper at every sample from ``onset_index`` to the end.

    ``change`` is the :class:`AdvantageChange` immediately preceding the onset,
    or ``None`` when quantum is cheaper from the very first sample (no change
    observed). This describes the *observed domain only*; it is not evidence
    about ``n > n[-1]``.
    """
    onset_index: int
    n_onset: float
    change: Optional[AdvantageChange]


def parity_indices(n, classical, quantum) -> np.ndarray:
    """Indices where ``classical == quantum`` exactly (notion 1)."""
    _, c, q = _validate_triple(n, classical, quantum)
    return np.flatnonzero((c - q) == 0).astype(int)


def _sign_runs(s: np.ndarray):
    """Yield ``(value, start, stop_inclusive)`` for maximal runs of equal sign
    (−1, 0, +1) — not of equal cost."""
    start = 0
    for i in range(1, s.size + 1):
        if i == s.size or s[i] != s[start]:
            yield int(s[start]), start, i - 1
            start = i


def advantage_changes(n, classical, quantum) -> list[AdvantageChange]:
    """All changes of the cheaper side, in increasing ``n`` (notions 2–3).

    * A strict sign flip between adjacent samples is a ``"bracket"`` change.
    * A run of exact-parity samples with *opposite* non-zero signs on both
      sides is a ``"parity"`` change spanning that run.
    * A parity run with the *same* sign on both sides (tangential equality),
      or at either end of the domain, is **not** a change of advantage.
    """
    n, c, q = _validate_triple(n, classical, quantum)
    diff = c - q
    s = np.sign(diff).astype(int)
    runs = list(_sign_runs(s))
    out: list[AdvantageChange] = []
    for k, (val, a, b) in enumerate(runs):
        if val != 0:
            # strict flip to the next non-zero run with no zeros between
            if k + 1 < len(runs) and runs[k + 1][0] != 0:
                i = b
                d0, d1 = diff[i], diff[i + 1]
                # Interpolate only at sign changes. Exact intermediates avoid
                # overflow for opposite slopes or coordinates near float limits.
                left, right = Fraction(float(n[i])), Fraction(float(n[i + 1]))
                start_diff, end_diff = Fraction(float(d0)), Fraction(float(d1))
                weight = start_diff / (start_diff - end_diff)
                out.append(AdvantageChange(
                    kind="bracket", left_index=i, right_index=i + 1,
                    n_left=float(n[i]), n_right=float(n[i + 1]),
                    n_estimate=float(left + weight * (right - left)),
                    to_quantum=bool(d1 > 0)))
            continue
        # parity run a..b
        left = runs[k - 1][0] if k > 0 else 0
        right = runs[k + 1][0] if k + 1 < len(runs) else 0
        if left != 0 and right != 0 and left != right:
            out.append(AdvantageChange(
                kind="parity", left_index=a, right_index=b,
                n_left=float(n[a]), n_right=float(n[b]),
                n_estimate=float(n[a]), to_quantum=bool(right > 0)))
    return out


def first_quantum_advantage(n, classical, quantum) -> Optional[float]:
    """Smallest sampled ``n`` with ``classical > quantum`` strictly, or
    ``None`` (notion 4). Equality does not count."""
    n, c, q = _validate_triple(n, classical, quantum)
    idx = np.flatnonzero((c - q) > 0)
    return None if idx.size == 0 else float(n[idx[0]])


def sustained_quantum_advantage(n, classical, quantum) -> Optional[SustainedAdvantage]:
    """Onset of the trailing run on which quantum is strictly cheaper at
    every remaining sample (notion 5), or ``None`` if the final sample is
    not strictly quantum-cheaper (including exact equality at the end).

    Observed-domain statement only; never extrapolates past ``n[-1]``.
    """
    n, c, q = _validate_triple(n, classical, quantum)
    diff = c - q
    if not diff[-1] > 0:
        return None
    nonpos = np.flatnonzero(diff <= 0)
    onset = 0 if nonpos.size == 0 else int(nonpos[-1]) + 1
    change = None
    for ch in reversed(advantage_changes(n, c, q)):
        if ch.to_quantum and ch.right_index + (1 if ch.kind == "parity" else 0) == onset:
            change = ch
            break
    return SustainedAdvantage(onset_index=onset, n_onset=float(n[onset]), change=change)


def asymptotic_quantum_advantage(classical: tuple, quantum: tuple) -> Optional[bool]:
    """Notion 6: does the *model form* make quantum cheaper for all
    sufficiently large ``n``? Decided from descriptors, never from samples.

    Descriptors: ``("poly", exponent)`` or ``("exp", rate, base)`` (default base 2).
    Returns ``True`` (quantum eventually cheaper), ``False`` (classical
    eventually cheaper), or ``None`` (same growth order — constants decide,
    which is outside what this function will assert). Exponential log growth
    rates indistinguishable at the comparison precision also return ``None``.
    """
    def order(d):
        match d:
            case ("poly", exponent):
                exponent = float(exponent)
                if np.isfinite(exponent) and exponent >= 0:
                    return (0, Decimal(exponent))
            case ("exp", rate) | ("exp", rate, _):
                rate = float(rate)
                base = float(d[2]) if len(d) == 3 else 2.0
                if np.isfinite(rate) and rate >= 0 and np.isfinite(base) and base > 1:
                    if rate == 0:
                        return (0, Decimal(0))
                    return (1, Decimal(rate) * Decimal(base).ln())
        raise ModelError(f"invalid model descriptor {d!r}")

    # Binary64 logs can assign different rates to 125**n and 5**(3*n).
    # Compare well beyond input precision, allowing for rounding in both the
    # logarithm and the product. Polynomial exponents need no arithmetic.
    with localcontext(Context(prec=64)):
        oc, oq = order(classical), order(quantum)
        if oc[0] == oq[0] == 1:
            largest = max(oc[1], oq[1])
            if abs(oc[1] - oq[1]) <= 4 * (largest.next_plus() - largest):
                return None
        return None if oc == oq else oc > oq
