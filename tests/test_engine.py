import pytest
from calculator.engine import ArithmeticEngine

@pytest.fixture
def engine():
    return ArithmeticEngine()

# zadanie 1 - testy add
def test_add_returns_sum_of_two_positive_numbers(engine):
    assert engine.add(2, 3) == 5


def test_add_returns_zero_for_two_zeros(engine):
    assert engine.add(0, 0) == 0

def test_add_returns_sum_of_negative_and_positive_number(engine):
    assert engine.add(-5, 3) == -2

# zadanie 2 - testy subtract

def test_subtract_returns_difference_of_two_positive_numbers(engine):
    assert engine.subtract(10,3) == 7

def test_subtract_positive_and_negative_number(engine):
    assert engine.subtract(10,-3) == 13

def test_subtract_with_zero_returns_original_number(engine):
    assert engine.subtract(10, 0) == 10

def test_subtract_large_numbers_near_qword_boundary(engine):
        assert engine.subtract(2**63 - 1, 1) == 2**63 - 2