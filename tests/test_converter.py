import pytest
from calculator.converter import BaseConverter

@pytest.fixture
def converter():
    return BaseConverter()

# zadanie 2 - testy add
def test_convert_dec_to_hex(converter):
    assert converter.convert_dec_to_hex(255) == '0xff'

def test_convert_dec_to_hex(converter):
    assert converter.convert_dec_to_hex(0) == '0x00'