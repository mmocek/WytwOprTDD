from typing import Callable

from calculator.converter import BaseConverter, validate_word_size, wrap_to_word_size
from calculator.engine import ArithmeticEngine
from calculator.parser import normalize_base


WORD_SIZE_MAP = {
    "BYTE": 8,
    "WORD": 16,
    "DWORD": 32,
    "QWORD": 64,
}


class ProgrammerCalculator:
    def __init__(self) -> None:
        self.base: str = "DEC"
        self.word_size: int = 64
        self.value: int = 0
        self.history: list[str] = []
        self._converter = BaseConverter()
        self._engine = ArithmeticEngine()

    def set_base(self, base: str) -> None:
        self.base = normalize_base(base)

    def set_word_size(self, word_size: int | str) -> None:
        if isinstance(word_size, str):
            key = word_size.upper()
            if key not in WORD_SIZE_MAP:
                raise ValueError(f"Nieznany rozmiar słowa: {word_size}")
            self.word_size = WORD_SIZE_MAP[key]
        else:
            validate_word_size(word_size)
            self.word_size = word_size
        self.value = wrap_to_word_size(self.value, self.word_size)

    def set_value(self, value: int) -> None:
        self.value = wrap_to_word_size(value, self.word_size)

    def get_display(self) -> str:
        return self._converter.to_base(self.value, self.base, bits=self.word_size)
    
    def input_value(self, text: str) -> int:
        self.value = self._converter.from_base(text, self.base, bits=self.word_size)
        return self.value

    def clear(self) -> None:
        self.value = 0

    def _apply_binary_op(self, op: Callable[[int, int], int], a: int, b: int) -> int:
        self.value = wrap_to_word_size(op(a, b), self.word_size)
        return self.value

    def add(self, a: int, b: int) -> int:
        return self._apply_binary_op(self._engine.add, a, b)

    def subtract(self, a: int, b: int) -> int:
        return self._apply_binary_op(self._engine.subtract, a, b)

    def multiply(self, a: int, b: int) -> int:
        return self._apply_binary_op(self._engine.multiply, a, b)

    def divide(self, a: int, b: int) -> int:
        return self._apply_binary_op(self._engine.divide, a, b)
