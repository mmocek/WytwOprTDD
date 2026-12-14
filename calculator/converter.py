from calculator.parser import BASES, DIGITS, InputParser, normalize_base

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

    def _divide_to_digits(self, n: int, radix: int) -> str:
        if n == 0:
            return "0"
        remainders = []
        while n > 0:
            n, rem = divmod(n, radix)
            remainders.append(DIGITS[rem])
        return "".join(reversed(remainders))

    def to_base(self, value: int, base: str, bits: int = 64) -> str:
        validate_word_size(bits)
        base_upper = normalize_base(base)
        radix = BASES[base_upper]

        if base_upper == "DEC":
            signed_val = wrap_to_word_size(value, bits)
            digits = self._divide_to_digits(abs(signed_val), radix)
            return f"-{digits}" if signed_val < 0 else digits

        unsigned_val = value & ((1 << bits) - 1)
        return self._divide_to_digits(unsigned_val, radix)

    def from_base(self, text: str, base: str, bits: int = 64) -> int:
        raw = self._parser.parse(text, base)
        return wrap_to_word_size(raw, bits)

    def dec_to_hex(self, value: int, bits: int = 64) -> str:
        return self.to_base(value, "HEX", bits=bits)

    def dec_to_oct(self, value: int, bits: int = 64) -> str:
        return self.to_base(value, "OCT", bits=bits)

    def hex_to_dec(self, text: str, bits: int = 64) -> int:
        return self.from_base(text, "HEX", bits=bits)

    def dec_to_bin(self, value: int, bits: int = 64) -> str:
        return self.to_base(value, "BIN", bits=bits)

    def convert(self, text: str, from_base: str, to_base: str, bits: int = 64) -> str:
        dec_value = self.from_base(text, from_base, bits=bits)
        return self.to_base(dec_value, to_base, bits=bits)