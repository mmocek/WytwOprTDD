import pytest
from calculator.converter import BaseConverter
import ctypes

@pytest.fixture
def converter():
    return BaseConverter()

# zadanie 1 - testy dec to hex
def test_convert_dec_to_hex_255(converter):
    assert converter.dec_to_hex(255) == 'FF'

def test_convert_dec_to_hex_0(converter):
    assert converter.dec_to_hex(0) == '0'

def test_convert_dec_to_hex_16(converter):
    assert converter.dec_to_hex(16) == '10'

def test_convert_dec_to_hex_minus_1(converter):
    assert converter.dec_to_hex(-1, 8) == 'FF'

# zadanie 2 - testy hex to dec:
def test_hex_to_dec_handles_zero_and_typical_values(converter):
    assert converter.hex_to_dec("0") == 0
    assert converter.hex_to_dec("2A") == 42
    assert converter.hex_to_dec("64") == 100
    assert converter.hex_to_dec("FF") == 255


def test_hex_to_dec_respects_byte_u2_boundaries(converter):
    assert converter.hex_to_dec("7F", bits=8) == 127
    assert converter.hex_to_dec("80", bits=8) == -128
    assert converter.hex_to_dec("FF", bits=8) == -1


def test_from_base_rejects_invalid_digits_for_given_base(converter):
    with pytest.raises(ValueError):
        converter.from_base("AF", "DEC")

# zadanie 2 - dec to oct
def test_dec_to_oct_handles_zero_typical_and_byte_boundary_values(converter):
    assert converter.dec_to_oct(0) == "0"
    assert converter.dec_to_oct(42) == "52"
    assert converter.dec_to_oct(100) == "144"
    assert converter.dec_to_oct(255) == "377"
    assert converter.dec_to_oct(127, bits=8) == "177"
    assert converter.dec_to_oct(-128, bits=8) == "200"
    assert converter.dec_to_oct(-1, bits=8) == "377"

# zadanie - dec to bin
def test_dec_to_bin_handles_zero_typical_and_byte_boundary_values(converter):
    assert converter.dec_to_bin(0) == "0"
    assert converter.dec_to_bin(42) == "101010"
    assert converter.dec_to_bin(100) == "1100100"
    assert converter.dec_to_bin(255) == "11111111"
    assert converter.dec_to_bin(127, bits=8) == "1111111"
    assert converter.dec_to_bin(-128, bits=8) == "10000000"
    assert converter.dec_to_bin(-1, bits=8) == "11111111"

def test_convert_between_non_decimal_bases_uses_dec_intermediate(converter):
    assert converter.convert("1A", "HEX", "DEC") == "26"
    assert converter.convert("1A", "HEX", "OCT") == "32"
    assert converter.convert("1A", "HEX", "BIN") == "11010"
    assert converter.convert("0", "BIN", "HEX") == "0"
    assert converter.convert("FF", "HEX", "DEC", bits=8) == "-1"