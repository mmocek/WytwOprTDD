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

@pytest.mark.parametrize(
    "word_size,max_val,overflow_val,expected_overflow,wrap_zero_val",
    [
        ("WORD", 32767, 32768, -32768, 65536),
        ("DWORD", 2147483647, 2147483648, -2147483648, 4294967296),
        ("QWORD", 2**63 - 1, 2**63, -(2**63), 2**64),
    ],
)
def test_word_dword_qword_boundaries_and_u2_overflow(
    calc, word_size, max_val, overflow_val, expected_overflow, wrap_zero_val
):
    calc.set_word_size(word_size)
    calc.set_value(max_val)
    assert calc.value == max_val

    calc.set_value(overflow_val)
    assert calc.value == expected_overflow

    calc.set_value(wrap_zero_val)
    assert calc.value == 0


def test_shrinking_qword_to_dword_and_dword_to_word_truncates_higher_bits(calc):
    calc.set_word_size("QWORD")
    calc.set_value(2**32)
    calc.set_word_size("DWORD")
    assert calc.value == 0

    calc.set_value(65536)
    calc.set_word_size("WORD")
    assert calc.value == 0


def test_arithmetic_result_wraps_in_u2_and_converts_on_base_switch(calc):
    calc.add(10, 5)
    calc.set_base("HEX")
    assert calc.get_display() == "F"
    calc.set_base("OCT")
    assert calc.get_display() == "17"
    calc.set_base("BIN")
    assert calc.get_display() == "1111"

    calc.set_word_size("BYTE")
    assert calc.add(127, 1) == -128


def test_input_value_validates_active_base_and_converts_across_bases(calc):
    calc.set_value(255)
    calc.set_base("HEX")
    assert calc.get_display() == "FF"
    calc.set_base("OCT")
    assert calc.get_display() == "377"
    calc.set_base("BIN")
    assert calc.get_display() == "11111111"

    calc.set_base("DEC")
    with pytest.raises(ValueError):
        calc.input_value("AF")


def test_clear_resets_value_after_division_by_zero_error(calc):
    with pytest.raises(ZeroDivisionError, match="Nie można dzielić przez zero"):
        calc.divide(5, 0)
    calc.clear()
    assert calc.value == 0
    assert calc.add(2, 2) == 4