import pytest
from app.core.calculator import add, subtract, multiply, calculate

@pytest.mark.parametrize("a, b, expected", [(2, 3, 5), (-1, 1, 0), (0.5, 0.25, 0.75)])
def test_add(a, b, expected):
    assert add(a, b) == expected


@pytest.mark.parametrize("a, b, expected", [(5, 3, 2), (3, 5, -2), (0, 0, 0)])
def test_subtract(a, b, expected):
    assert subtract(a, b) == expected


@pytest.mark.parametrize("a, b, expected", [(4, 3, 12), (-2, 3, -6), (5, 0, 0)])
def test_multiply(a, b, expected):
    assert multiply(a, b) == expected


def test_calculate():
    assert calculate(6, "*", 7) == 42


def test_invalid_operation():
    with pytest.raises(ValueError):
        calculate(1, "/", 2)
