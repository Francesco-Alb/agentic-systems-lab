import pytest

from agentic_systems_lab.fundamentals.tools import calculator, count_words


# Calculator tests
def test_addition():
    assert calculator(2, 3, "add") == 5


def test_subtraction():
    assert calculator(5, 3, "subtract") == 2


def test_multiplication():
    assert calculator(4, 3, "multiply") == 12


def test_division():
    assert calculator(10, 2, "divide") == 5


def test_division_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calculator(10, 0, "divide")


def test_unsupported_operation():
    with pytest.raises(ValueError, match="Unsupported operation"):
        calculator(2, 3, "power")


# Word count tests
def test_count_words():
    assert count_words("Agentic systems are interesting") == 4


def test_count_words_empty_text():
    assert count_words("") == 0
