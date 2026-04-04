"""Test for the math drill."""

import pytest
from math_drill import get_random_pair, calculate


# --- get_random_pair ---
def test_returns_two_values():
    a, b = get_random_pair(10, "+")
    assert a, b


def test_returns_ints():
    a, b = get_random_pair(10, "+", False)
    assert isinstance(a, int) and isinstance(b, int)


def test_returns_floats():
    a, b = get_random_pair(10, "+", True)
    assert isinstance(a, float) and isinstance(b, float)


def test_division_zero_guard():
    for _ in range(100):
        _, b = get_random_pair(10, "÷", False)
        assert b != 0

    for _ in range(100):
        _, b = get_random_pair(10, "÷", True)
        assert b != 0


# --- calculate ---
def test_addition():
    assert calculate(5, 5, "+", False) == 10


def test_subtraction():
    assert calculate(23, 14, "-", False) == 9


def test_multiplication():
    assert calculate(3, 5, "×", False) == 15


def test_division():
    assert calculate(23, 14, "÷", True) == 1.6


def test_unknown_sign_raises():
    with pytest.raises(ValueError):
        calculate(3, 6, "?", False)


# --- get_total_time ---
def test_total_time_under_60():
    times = [5, 6, 9]
    assert sum(times) == 20


def test_total_time_over_60():
    times = [15, 20, 30]
    total = sum(times)
    assert total > 60
    assert int(total // 60) == 1  # minutes
    assert int(total % 60) == 5  # seconds