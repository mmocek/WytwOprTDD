DIGITS = "0123456789ABCDEF"
BASES = {
    "BIN": 2,
    "OCT": 8,
    "DEC": 10,
    "HEX": 16,
}


def normalize_base(base: str) -> str:
    if not isinstance(base, str):
        raise ValueError(f"Nieznany system liczbowy: {base}")
    base_upper = base.upper()
    if base_upper not in BASES:
        raise ValueError(f"Nieznany system liczbowy: {base}")
    return base_upper


class InputParser:
    def _split_sign_and_digits(self, text: str, base_upper: str) -> tuple[bool, str]:
        negative = base_upper == "DEC" and text.startswith("-")
        digits_part = text[1:] if negative else text
        return negative, digits_part

    def is_valid(self, text: str, base: str) -> bool:
        base_upper = normalize_base(base)
        if not isinstance(text, str) or not text:
            return False
        _, digits_part = self._split_sign_and_digits(text, base_upper)
        if not digits_part:
            return False
        allowed = DIGITS[: BASES[base_upper]]
        return all(ch in allowed for ch in digits_part.upper())

    def parse(self, text: str, base: str) -> int:
        base_upper = normalize_base(base)
        if not self.is_valid(text, base_upper):
            raise ValueError(f"Nieprawidłowa wartość '{text}' dla systemu {base}")
        radix = BASES[base_upper]
        negative, digits_part = self._split_sign_and_digits(text, base_upper)

        total = 0
        for position, ch in enumerate(reversed(digits_part.upper())):
            digit_val = DIGITS.index(ch)
            total += digit_val * (radix ** position)
        return -total if negative else total