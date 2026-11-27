import pytest
from math_module import factorial


def test_factorial_of_five():
    assert factorial(5) == 120


def test_factorial_of_zero():
    assert factorial(0) == 1


def test_factorial_of_one():
    assert factorial(1) == 1


@pytest.mark.parametrize('n, expected', [
    (2, 2),
    (3, 6),
    (4, 24),
    (6, 720),
    (10, 3628800),
])
def test_factorial_parametrized(n, expected):
    assert factorial(n) == expected


def test_factorial_negative_raises():
    with pytest.raises(ValueError):
        factorial(-1)


def test_factorial_non_integer_raises():
    with pytest.raises(TypeError):
        factorial(2.5)