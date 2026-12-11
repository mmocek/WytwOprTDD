import pytest
from calculator.converter import BaseConverter
import ctypes

@pytest.fixture
def converter():
    return BaseConverter()

# zadanie 2 - testy add
def test_convert_dec_to_hex_255(converter):
    assert converter.convert_dec_to_hex(255) == '0xff'

def test_convert_dec_to_hex_0(converter):
    assert converter.convert_dec_to_hex(0) == '0x0'

def test_convert_dec_to_hex_16(converter):
    assert converter.convert_dec_to_hex(16) == '0x10'

def test_convert_dec_to_hex_minus_1(converter):
    assert converter.convert_dec_to_hex(-1) == '0xff'