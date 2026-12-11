import pytest
from calculator.converter import BaseConverter
import ctypes

@pytest.fixture
def converter():
    return BaseConverter()

# zadanie 1 - testy (int -> hex) 
def test_convert_dec_to_hex_255(converter):
    assert converter.convert_dec_to_hex(255, "int") == '0xff'

def test_convert_dec_to_hex_0(converter):
    assert converter.convert_dec_to_hex(0, "int") == '0x0'

def test_convert_dec_to_hex_16(converter):
    assert converter.convert_dec_to_hex(16, "int") == '0x10'

def test_convert_dec_to_hex_minus_1(converter):
    assert converter.convert_dec_to_hex(-1, "BYTE") == '0xff'

# zadanie 2 - testy pozostalych
def test_convert_hex_to_dec_255(converter):
    assert converter.convert_hex_to_dec('0xff', "int") == 255

def test_convert_hex_to_dec_0(converter):
    assert converter.convert_hex_to_dec('0x0', "int") == 0

def test_convert_hex_to_dec_100(converter):
    assert converter.convert_hex_to_dec('0x64', "int") == 100

def test_convert_hex_to_dec_42(converter):
    assert converter.convert_hex_to_dec('0x2a', "int") == 42

def test_convert_hex_to_dec_blad(converter):
    assert converter.convert_hex_to_dec('xsd', "int") == 'blad'