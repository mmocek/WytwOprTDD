import pytest
from calculator.calc import ProgrammerCalculator


@pytest.fixture
def calc():
    return ProgrammerCalculator()


def test_environment_runs():
    calc = ProgrammerCalculator()
    assert calc is not None


def test_default_state_is_qword_dec_zero(calc):
    assert calc.word_size == 64
    assert calc.base == "DEC"
    assert calc.value == 0
    assert calc.get_display() == "0"


def test_byte_accepts_max_positive_value_127(calc):
    calc.set_word_size("BYTE")
    calc.set_value(127)
    assert calc.word_size == 8
    assert calc.value == 127
    assert calc.get_display() == "127"