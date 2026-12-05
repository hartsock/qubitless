"""Edge-case tests for src/crossover.py (REVIEW item 9).

Covers: no crossover, one crossover, multiple crossovers, exact equality at a
sampled point, classical advantage throughout, quantum advantage throughout,
invalid inputs — and that no crossover is ever fabricated from the last
plotted value.
"""
import pathlib
import sys

import pytest

from conftest import require_or_skip

np = require_or_skip("numpy")

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
from crossover import (  # noqa: E402
    ModelError,
    cost_ratio,
    crossover_indices,
    exponential_cost,
    first_crossover,
    polynomial_cost,
    sustained_crossover,
)


def test_one_crossover_matches_fig4_constants():
    n = np.linspace(1, 55, 900)
    c = exponential_cost(n, 0.05, 0.5)
    q = polynomial_cost(n, 1.0, 3.0)
    idx = crossover_indices(n, c, q)
    assert idx.size == 1
    first = first_crossover(n, c, q)
    assert first == sustained_crossover(n, c, q)
    assert 40 <= first <= 42                       # n* ≈ 41 in the essay
    assert first != n[-1]                          # not the last plotted value


def test_no_crossover_returns_none_not_last_value():
    n = np.linspace(1, 20, 50)
    c = polynomial_cost(n, 1.0, 5.0)
    q = polynomial_cost(n, 1.0, 2.0)
    # n^5 > n^2 for n > 1; at n = 1 they are equal (exact-equality case below)
    n2 = n[1:]
    c2, q2 = c[1:], q[1:]
    assert crossover_indices(n2, c2, q2).size == 0
    assert first_crossover(n2, c2, q2) is None
    assert sustained_crossover(n2, c2, q2) is None


def test_quantum_advantage_throughout():
    n = np.linspace(2, 100, 20)
    c = polynomial_cost(n, 10.0, 3.0)
    q = polynomial_cost(n, 1.0, 1.0)
    assert np.all(cost_ratio(c, q) > 1)
    assert first_crossover(n, c, q) is None


def test_classical_advantage_throughout():
    n = np.linspace(2, 100, 20)
    c = polynomial_cost(n, 1.0, 1.0)
    q = polynomial_cost(n, 10.0, 3.0)
    assert np.all(cost_ratio(c, q) < 1)
    assert first_crossover(n, c, q) is None
    assert sustained_crossover(n, c, q) is None


def test_exact_equality_at_sampled_point():
    n = np.array([1.0, 2.0, 3.0])
    c = np.array([1.0, 4.0, 9.0])
    q = np.array([1.0, 2.0, 3.0])
    assert list(crossover_indices(n, c, q)) == [0]
    assert first_crossover(n, c, q) == 1.0


def test_multiple_crossovers_first_vs_sustained():
    n = np.arange(1.0, 8.0)                        # 1..7
    c = np.array([1, 3, 1, 3, 1, 3, 3.0])          # classical
    q = np.array([2, 2, 2, 2, 2, 2, 2.0])          # quantum
    # sign(c-q): - + - + - + +  -> flips at 0,1,2,3,4 ; sustained from index 4
    idx = crossover_indices(n, c, q)
    assert list(idx) == [0, 1, 2, 3, 4]
    assert first_crossover(n, c, q) == 1.0
    assert sustained_crossover(n, c, q) == 5.0


def test_sustained_is_none_when_final_regime_is_classical():
    n = np.arange(1.0, 5.0)
    c = np.array([1, 3, 1, 1.0])
    q = np.array([2, 2, 2, 2.0])
    assert first_crossover(n, c, q) == 1.0
    assert sustained_crossover(n, c, q) is None


@pytest.mark.parametrize("bad", [
    lambda: polynomial_cost([1.0], 1.0, 2.0),                  # too few samples
    lambda: polynomial_cost([3.0, 2.0, 1.0], 1.0, 2.0),        # not increasing
    lambda: polynomial_cost([1.0, 2.0], 0.0, 2.0),             # zero coeff
    lambda: polynomial_cost([1.0, 2.0], 1.0, -1.0),            # negative exp
    lambda: exponential_cost([1.0, 2.0], 1.0, 0.5, base=1.0),  # base <= 1
    lambda: exponential_cost([1.0, 1e6], 1.0, 1.0),            # overflow
    lambda: cost_ratio([1.0, -1.0], [1.0, 1.0]),               # non-positive
    lambda: cost_ratio([1.0, 2.0], [1.0]),                     # shape mismatch
    lambda: crossover_indices([1.0, 2.0], [1.0, np.nan], [1.0, 1.0]),
])
def test_invalid_inputs_raise(bad):
    with pytest.raises(ModelError):
        bad()
