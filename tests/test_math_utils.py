import pytest

from src.math_utils import add, divide


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(1, 2, 3), (-1, 1, 0), (0, 0, 0), (-1, -1, -2), (1, -1, 0)],
)
def test_add(a, b, expected):
    assert add(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(6, 3, 2), (5, 2, 2.5), (-6, 2, -3), (6, -2, -3), (-6, -2, 3), (0, 2, 0)],
)
def test_divide(a, b, expected):
    assert divide(a, b) == expected


@pytest.mark.parametrize("numerator", [1, 0, -1])
def test_divide_by_zero(numerator):
    with pytest.raises(ValueError, match="Division by zero"):
        divide(numerator, 0)
