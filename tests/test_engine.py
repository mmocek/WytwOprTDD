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