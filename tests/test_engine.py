import pytest
from calculator.engine import ArithmeticEngine

@pytest.fixture
def engine():
    return ArithmeticEngine()

# zadanie 2 - testy add
def test_add_returns_sum_of_two_positive_numbers(engine):
    assert engine.add(2, 3) == 5


def test_add_returns_zero_for_two_zeros(engine):
    assert engine.add(0, 0) == 0

def test_add_returns_sum_of_negative_and_positive_number(engine):
    assert engine.add(-5, 3) == -2

# zadanie 3 - testy subtract
def test_subtract_returns_difference_of_two_positive_numbers(engine):
    assert engine.subtract(10,3) == 7

def test_subtract_positive_and_negative_number(engine):
    assert engine.subtract(10,-3) == 13

def test_subtract_with_zero_returns_original_number(engine):
    assert engine.subtract(10, 0) == 10

def test_subtract_large_numbers_near_qword_boundary(engine):
        assert engine.subtract(2**63 - 1, 1) == 2**63 - 2

# zadanie 3 - testy multiply
def test_multiply_returns_product_of_two_positive_numbers(engine):
        assert engine.multiply(6, 7) == 42

def test_multiply_positive_and_negative_number(engine):
     assert engine.multiply(-5, 5) == -25

def test_multiply_by_zero_returns_zero(engine):
    assert engine.multiply(123, 0) == 0

def test_multiply_large_numbers_near_qword_boundary(engine):
    assert engine.multiply(2**62 - 1, 2) == 2**63 - 2

# zadanie 3 - testy divide
def test_divide_returns_quotient_of_two_positive_numbers(engine):
     assert engine.divide(10,5) == 2

def test_divide_truncates_positive_fraction(engine):
        assert engine.divide(7, 2) == 3

def test_divide_truncates_negative_number_toward_zero(engine):
    assert engine.divide(-7, 2) == -3

def test_divide_zero_by_nonzero_returns_zero(engine):
    assert engine.divide(0, 5) == 0

def test_divide_large_qword_number_preserves_precision(engine):
    assert engine.divide(2**63 - 1, 2) == 2**62 - 1

def test_divide_by_zero_raises_zero_division_error(engine):
    with pytest.raises(ZeroDivisionError, match="Nie można dzielić przez zero"):
        engine.divide(10, 0)

def test_divide_zero_by_zero_raises_undefined_result_error(engine):
    with pytest.raises(ZeroDivisionError, match="Wynik jest niezdefiniowany"):
        engine.divide(0, 0)