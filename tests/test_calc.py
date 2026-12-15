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

def test_byte_truncates_128_to_minus_128_in_u2(calc):
    calc.set_word_size("BYTE")
    calc.set_value(128)
    assert calc.value == -128


def test_byte_truncates_256_to_0(calc):
    calc.set_word_size("BYTE")
    calc.set_value(256)
    assert calc.value == 0

def test_changing_dword_to_byte_truncates_256_to_0(calc):
    calc.set_word_size("DWORD")
    calc.set_value(256)
    assert calc.value == 256
    calc.set_word_size("BYTE")
    assert calc.value == 0


def test_changing_dword_to_byte_reinterprets_255_and_128_in_u2(calc):
    calc.set_word_size("DWORD")
    calc.set_value(255)
    calc.set_word_size("BYTE")
    assert calc.value == -1

    calc.set_word_size("DWORD")
    calc.set_value(128)
    calc.set_word_size("BYTE")
    assert calc.value == -128


def test_expanding_word_size_preserves_negative_value_sign(calc):
    calc.set_word_size("BYTE")
    calc.set_value(-1)
    calc.set_base("HEX")
    assert calc.get_display() == "FF"
    calc.set_word_size("WORD")
    assert calc.value == -1
    assert calc.get_display() == "FFFF"