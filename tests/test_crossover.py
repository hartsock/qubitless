"""Regression tests for src/crossover.py (REVIEW round two, R2-02).

Distinguishes exact parity, bracketed crossover, interpolated estimate, first
observed quantum advantage, sustained advantage within the sampled domain,
and asymptotic (model-form) advantage. Covers: tangential equality without a
change of advantage, multiple consecutive parity points, quantum advantage
throughout, classical advantage throughout, crossovers between samples,
multiple changes of advantage, exact equality at the final sample, and
overflow/underflow validation of every cost function.
"""
import pathlib
import sys

import pytest

from conftest import require_or_skip

np = require_or_skip("numpy")

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
from crossover import (  # noqa: E402
    ModelError,
    advantage_changes,
    asymptotic_quantum_advantage,
    cost_ratio,
    exponential_cost,
    first_quantum_advantage,
    parity_indices,
    polynomial_cost,
    sustained_quantum_advantage,
)

Q = np.array  # brevity


# --------------------------------------------------------------------------- #
# Figure 4 constants
# --------------------------------------------------------------------------- #

def test_fig4_constants_single_bracketed_crossover():
    n = np.linspace(1, 55, 900)
    c = exponential_cost(n, 0.05, 0.5)
    q = polynomial_cost(n, 1.0, 3.0)
    ch = advantage_changes(n, c, q)
    assert len(ch) == 1
    assert ch[0].kind == "bracket" and ch[0].to_quantum
    assert ch[0].n_left < ch[0].n_estimate < ch[0].n_right
    sus = sustained_quantum_advantage(n, c, q)
    assert sus is not None
    assert sus.change == ch[0]
    assert sus.onset_index == ch[0].right_index
    assert 40 <= sus.n_onset <= 42                 # n* ≈ 41 in the essay
    assert sus.n_onset != n[-1]                    # never the last plotted value
    assert first_quantum_advantage(n, c, q) == sus.n_onset
    assert asymptotic_quantum_advantage(("exp", 0.5), ("poly", 3)) is True


# --------------------------------------------------------------------------- #
# Parity vs. change of advantage
# --------------------------------------------------------------------------- #

def test_tangential_equality_is_parity_but_not_a_change():
    n = Q([1.0, 2.0, 3.0, 4.0])
    c = Q([1.0, 2.0, 1.0, 1.0])     # touches quantum at n=2 and leaves again
    q = Q([2.0, 2.0, 2.0, 2.0])
    assert list(parity_indices(n, c, q)) == [1]
    assert advantage_changes(n, c, q) == []
    assert first_quantum_advantage(n, c, q) is None
    assert sustained_quantum_advantage(n, c, q) is None


def test_multiple_consecutive_parity_points_form_one_change():
    n = Q([1.0, 2.0, 3.0, 4.0, 5.0])
    c = Q([1.0, 2.0, 2.0, 2.0, 3.0])  # - 0 0 0 +
    q = Q([2.0, 2.0, 2.0, 2.0, 2.0])
    assert list(parity_indices(n, c, q)) == [1, 2, 3]
    ch = advantage_changes(n, c, q)
    assert len(ch) == 1
    assert ch[0].kind == "parity"
    assert (ch[0].left_index, ch[0].right_index) == (1, 3)
    assert ch[0].n_estimate == 2.0 and ch[0].to_quantum
    assert first_quantum_advantage(n, c, q) == 5.0
    sus = sustained_quantum_advantage(n, c, q)
    assert sus.onset_index == 4 and sus.change == ch[0]


def test_parity_at_domain_edge_is_not_a_change():
    n = Q([1.0, 2.0, 3.0])
    c = Q([1.0, 4.0, 9.0])
    q = Q([1.0, 2.0, 3.0])            # equal at n=1, quantum cheaper after
    assert list(parity_indices(n, c, q)) == [0]
    assert advantage_changes(n, c, q) == []
    assert first_quantum_advantage(n, c, q) == 2.0
    sus = sustained_quantum_advantage(n, c, q)
    assert sus.onset_index == 1 and sus.change is None


def test_exact_equality_at_final_sample_is_not_sustained():
    n = Q([1.0, 2.0, 3.0])
    c = Q([1.0, 3.0, 2.0])
    q = Q([2.0, 2.0, 2.0])            # - + 0
    assert list(parity_indices(n, c, q)) == [2]
    ch = advantage_changes(n, c, q)
    assert len(ch) == 1 and ch[0].kind == "bracket"
    assert first_quantum_advantage(n, c, q) == 2.0
    assert sustained_quantum_advantage(n, c, q) is None


# --------------------------------------------------------------------------- #
# Advantage throughout
# --------------------------------------------------------------------------- #

def test_quantum_advantage_throughout():
    n = np.linspace(2, 100, 20)
    c = polynomial_cost(n, 10.0, 3.0)
    q = polynomial_cost(n, 1.0, 1.0)
    assert np.all(cost_ratio(c, q) > 1)
    assert advantage_changes(n, c, q) == []
    assert first_quantum_advantage(n, c, q) == n[0]
    sus = sustained_quantum_advantage(n, c, q)
    assert sus.onset_index == 0 and sus.change is None


def test_classical_advantage_throughout():
    n = np.linspace(2, 100, 20)
    c = polynomial_cost(n, 1.0, 1.0)
    q = polynomial_cost(n, 10.0, 3.0)
    assert np.all(cost_ratio(c, q) < 1)
    assert advantage_changes(n, c, q) == []
    assert first_quantum_advantage(n, c, q) is None
    assert sustained_quantum_advantage(n, c, q) is None


# --------------------------------------------------------------------------- #
# Between-sample and multiple crossovers
# --------------------------------------------------------------------------- #

def test_crossover_between_samples_is_bracketed_and_interpolated():
    n = Q([0.0, 10.0])
    c = Q([1.0, 4.0])
    q = Q([3.0, 2.0])                 # diff: -2, +2 -> crosses at n=5
    ch = advantage_changes(n, c, q)
    assert len(ch) == 1
    assert ch[0].kind == "bracket"
    assert (ch[0].n_left, ch[0].n_right) == (0.0, 10.0)
    assert ch[0].n_estimate == pytest.approx(5.0)
    assert ch[0].to_quantum
    # first observed advantage is the *sampled* point, not the estimate
    assert first_quantum_advantage(n, c, q) == 10.0


def test_multiple_changes_of_advantage():
    n = np.arange(1.0, 8.0)                        # 1..7
    c = Q([1, 3, 1, 3, 1, 3, 3.0])
    q = Q([2, 2, 2, 2, 2, 2, 2.0])                 # signs: - + - + - + +
    ch = advantage_changes(n, c, q)
    assert [x.left_index for x in ch] == [0, 1, 2, 3, 4]
    assert [x.to_quantum for x in ch] == [True, False, True, False, True]
    assert first_quantum_advantage(n, c, q) == 2.0
    sus = sustained_quantum_advantage(n, c, q)
    assert sus.onset_index == 5 and sus.n_onset == 6.0
    assert sus.change == ch[-1]


def test_interpolation_with_extreme_finite_costs_and_coordinates():
    with np.errstate(over="raise"):
        change, = advantage_changes([-1e308, 1e308], [1, 1e308], [1e308, 1])
    assert change.n_estimate == 0.0


def test_sustained_is_none_when_final_regime_is_classical():
    n = np.arange(1.0, 5.0)
    c = Q([1, 3, 1, 1.0])
    q = Q([2, 2, 2, 2.0])
    assert first_quantum_advantage(n, c, q) == 2.0
    assert sustained_quantum_advantage(n, c, q) is None


# --------------------------------------------------------------------------- #
# Asymptotic (model-form) advantage never comes from samples
# --------------------------------------------------------------------------- #

def test_asymptotic_advantage_is_from_model_form_only():
    assert asymptotic_quantum_advantage(("exp", 0.5), ("poly", 3)) is True
    assert asymptotic_quantum_advantage(("poly", 2), ("poly", 5)) is False
    assert asymptotic_quantum_advantage(("poly", 3), ("poly", 3)) is None
    assert asymptotic_quantum_advantage(("exp", 1.0, 2.0), ("exp", 1.0, 2.0)) is None
    with pytest.raises(ModelError):
        asymptotic_quantum_advantage(("log", 1), ("poly", 1))


def test_equivalent_exponential_bases_and_adjacent_distinct_rates():
    folded = ("exp", 1, 125)
    expanded = ("exp", 3, 5)
    assert asymptotic_quantum_advantage(folded, expanded) is None
    assert asymptotic_quantum_advantage(expanded, folded) is None
    faster = ("exp", np.nextafter(3.0, 4.0), 5)
    assert asymptotic_quantum_advantage(faster, folded) is True
    assert asymptotic_quantum_advantage(folded, faster) is False


# --------------------------------------------------------------------------- #
# Validation, overflow, underflow
# --------------------------------------------------------------------------- #

@pytest.mark.parametrize("bad", [
    lambda: polynomial_cost([1.0], 1.0, 2.0),                  # too few samples
    lambda: polynomial_cost([3.0, 2.0, 1.0], 1.0, 2.0),        # not increasing
    lambda: polynomial_cost([1.0, 2.0], 0.0, 2.0),             # zero coeff
    lambda: polynomial_cost([1.0, 2.0], 1.0, -1.0),            # negative exp
    lambda: polynomial_cost([1.0, 1e200], 1.0, 2.0),           # poly overflow
    lambda: polynomial_cost([0.5, 1.0], 1e-300, 400.0),        # poly underflow
    lambda: exponential_cost([1.0, 2.0], 1.0, 0.5, base=1.0),  # base <= 1
    lambda: asymptotic_quantum_advantage(("exp", 1, 1), ("poly", 2)),
    lambda: exponential_cost([1.0, 1e6], 1.0, 1.0),            # exp overflow
    lambda: cost_ratio([1.0, -1.0], [1.0, 1.0]),               # non-positive
    lambda: cost_ratio([1.0, 2.0], [1.0]),                     # shape mismatch
    lambda: cost_ratio([1e300, 1e300], [1e-300, 1.0]),         # ratio overflow
    lambda: cost_ratio([1e-300, 1.0], [1e300, 1.0]),           # ratio underflow
    lambda: advantage_changes([1.0, 2.0], [1.0, np.nan], [1.0, 1.0]),
    lambda: advantage_changes([1.0, 2.0], [1.0, 2.0], [1.0]),  # shape mismatch
])
def test_invalid_inputs_raise(bad):
    with pytest.raises(ModelError):
        bad()
