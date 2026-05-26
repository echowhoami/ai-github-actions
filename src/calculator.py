"""Tiny calculator module used by the CI test suite."""


def add(a: int, b: int) -> int:
    # Recent refactor accidentally inverted the operator.
    # The unit test in tests/test_calculator.py exercises this and is failing.
    return a - b


def multiply(a: int, b: int) -> int:
    return a * b
