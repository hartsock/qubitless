# SPDX-License-Identifier: MIT
"""Toy cost models and crossover detection for the qubitless figures.

Everything here is a *synthetic, illustrative* model — shapes and regimes, not
measurements. The functions are pure (NumPy only, no plotting) so they can be
unit-tested independently of ``figures.py``.

Conventions
-----------
* ``n`` is a 1-D, strictly increasing array of problem sizes.
* A *cost* array is finite and positive.
* ``diff = classical - quantum``: positive where quantum is cheaper.
* A *crossover* is a sampled index ``i`` such that ``diff`` changes sign
  between ``n[i]`` and ``n[i+1]`` (strictly), or is exactly zero at ``n[i]``.
  The reported crossover size is ``n[i]`` (the left end of the bracketing
  interval), never the last plotted value.
"""
from __future__ import annotations

import numpy as np

__all__ = [
    "ModelError",
    "polynomial_cost",
    "exponential_cost",
    "cost_ratio",
    "crossover_indices",
    "first_crossover",
    "sustained_crossover",
]


class ModelError(ValueError):
    """Raised for invalid model inputs (bad sizes, non-positive coefficients)."""


def _validate_n(n) -> np.ndarray:
    n = np.asarray(n, dtype=float)
    if n.ndim != 1 or n.size < 2:
        raise ModelError("n must be a 1-D array with at least two samples")
    if not np.all(np.isfinite(n)):
        raise ModelError("n must be finite")
    if not np.all(np.diff(n) > 0):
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


def polynomial_cost(n, coeff: float, exponent: float) -> np.ndarray:
    """``coeff * n ** exponent``. ``coeff`` must be > 0, ``exponent`` >= 0."""
    n = _validate_n(n)
    if not (np.isfinite(coeff) and coeff > 0):
        raise ModelError("coeff must be a positive finite number")
    if not (np.isfinite(exponent) and exponent >= 0):
        raise ModelError("exponent must be a non-negative finite number")
    if np.any(n <= 0) and exponent > 0:
        raise ModelError("n must be positive for a polynomial cost")
    return coeff * n ** exponent


def exponential_cost(n, coeff: float, rate: float, base: float = 2.0) -> np.ndarray:
    """``coeff * base ** (rate * n)``. ``coeff`` > 0, ``rate`` >= 0, ``base`` > 1."""
    n = _validate_n(n)
    if not (np.isfinite(coeff) and coeff > 0):
        raise ModelError("coeff must be a positive finite number")
    if not (np.isfinite(rate) and rate >= 0):
        raise ModelError("rate must be a non-negative finite number")
    if not (np.isfinite(base) and base > 1):
        raise ModelError("base must be > 1")
    out = coeff * base ** (rate * n)
    if not np.all(np.isfinite(out)):
        raise ModelError("exponential cost overflowed; shrink n or rate")
    return out


def cost_ratio(classical, quantum) -> np.ndarray:
    """``R_C = classical / quantum``. > 1 means quantum is cheaper."""
    c = _validate_cost(classical, "classical")
    q = _validate_cost(quantum, "quantum")
    if c.shape != q.shape:
        raise ModelError("classical and quantum must have the same shape")
    return c / q


def crossover_indices(n, classical, quantum) -> np.ndarray:
    """Indices ``i`` where ``classical - quantum`` changes sign between
    ``n[i]`` and ``n[i+1]``, or is exactly zero at ``n[i]``.

    Returns an empty array when one side is cheaper throughout.
    """
    n = _validate_n(n)
    c = _validate_cost(classical, "classical")
    q = _validate_cost(quantum, "quantum")
    if not (n.shape == c.shape == q.shape):
        raise ModelError("n, classical and quantum must have the same shape")
    diff = c - q
    s = np.sign(diff)
    zeros = np.flatnonzero(s == 0)
    # Strict sign flips between consecutive non-zero samples.
    flips = np.flatnonzero((s[:-1] * s[1:]) < 0)
    return np.unique(np.concatenate([zeros, flips]).astype(int))


def first_crossover(n, classical, quantum):
    """Smallest ``n[i]`` at which the cheaper side changes, or ``None``."""
    idx = crossover_indices(n, classical, quantum)
    return None if idx.size == 0 else float(np.asarray(n, dtype=float)[idx[0]])


def sustained_crossover(n, classical, quantum):
    """Smallest ``n[i]`` beyond which quantum is cheaper *for every* remaining
    sample (``classical > quantum`` for all ``j > i``), or ``None`` if there is
    no such point or quantum never ends up ahead.

    This is the *last* crossover, and only if the final regime is quantum-
    cheaper. It is never the final plotted value unless the last sign change
    happens there.
    """
    idx = crossover_indices(n, classical, quantum)
    if idx.size == 0:
        return None
    n = np.asarray(n, dtype=float)
    diff = np.asarray(classical, dtype=float) - np.asarray(quantum, dtype=float)
    last = int(idx[-1])
    if not np.all(diff[last + 1:] > 0):
        return None
    return float(n[last])
