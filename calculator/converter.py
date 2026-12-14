from calculator.parser import DIGITS, InputParser

VALID_WORD_SIZES = (8, 16, 32, 64)


def validate_word_size(bits: int) -> None:
    if bits not in VALID_WORD_SIZES:
        raise ValueError(f"Nieobsługiwany rozmiar słowa: {bits}")


def wrap_to_word_size(value: int, bits: int = 64) -> int:
    validate_word_size(bits)
    mask = (1 << bits) - 1
    unsigned = value & mask
    sign_bit = 1 << (bits - 1)
    return unsigned - (1 << bits) if unsigned >= sign_bit else unsigned


class BaseConverter:
    def __init__(self) -> None:
        self._parser = InputParser()

    def dec_to_hex(self, value: int, bits: int = 64) -> str:
        validate_word_size(bits)
        n = value & ((1 << bits) - 1)
        if n == 0:
            return "0"
        remainders = []
        while n > 0:
            n, rem = divmod(n, 16)
            remainders.append(DIGITS[rem])
        return "".join(reversed(remainders))

    def from_base(self, text: str, base: str, bits: int = 64) -> int:
        raw = self._parser.parse(text, base)
        return wrap_to_word_size(raw, bits)

    def hex_to_dec(self, text: str, bits: int = 64) -> int:
        return self.from_base(text, "HEX", bits=bits)