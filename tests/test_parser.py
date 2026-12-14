import pytest
from calculator.parser import InputParser


@pytest.fixture
def parser():
    return InputParser()


def test_is_valid_accepts_only_0_and_1_in_bin(parser):
    assert parser.is_valid("101010", "BIN") is True
    assert parser.is_valid("102", "BIN") is False
    assert parser.is_valid("1A", "BIN") is False


def test_is_valid_accepts_only_0_to_7_in_oct(parser):
    assert parser.is_valid("377", "OCT") is True
    assert parser.is_valid("89", "OCT") is False


def test_is_valid_rejects_hex_letters_in_dec_and_accepts_signed_digits(parser):
    assert parser.is_valid("255", "DEC") is True
    assert parser.is_valid("-128", "DEC") is True
    assert parser.is_valid("-", "DEC") is False
    assert parser.is_valid("1A", "DEC") is False
    assert parser.is_valid("", "DEC") is False


def test_is_valid_accepts_case_insensitive_hex_and_rejects_g(parser):
    assert parser.is_valid("ff", "HEX") is True
    assert parser.is_valid("1A", "HEX") is True
    assert parser.is_valid("1G", "HEX") is False


def test_parse_converts_valid_strings_and_raises_on_invalid_input(parser):
    assert parser.parse("FF", "HEX") == 255
    assert parser.parse("0", "HEX") == 0
    assert parser.parse("-42", "DEC") == -42
    with pytest.raises(ValueError):
        parser.parse("AF", "DEC")