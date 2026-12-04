# Architektura – Kalkulator programistyczny

Dokument opisuje podział aplikacji na moduły, ich odpowiedzialności, interfejsy publiczne oraz główne decyzje architektoniczne. Zgodnie z TDD interfejsy ustalamy przed kodowaniem, a implementację tworzymy przyrostowo w cyklach **Red–Green–Refactor**.

---

## 1. Diagram modułów

```mermaid
flowchart TD
    CALC["ProgrammerCalculator (calculator/calc.py) — główna klasa i stan"]
    CALC --> PARSER["InputParser (calculator/parser.py) — parser wejścia"]
    CALC --> ENGINE["ArithmeticEngine (calculator/engine.py) — silnik obliczeń"]
    CALC --> CONV["BaseConverter (calculator/converter.py) — konwerter systemów"]
    CALC --> BIT["BitwiseOperations (calculator/bitwise.py) — operacje bitowe"]
```

---

## 2. Moduły, odpowiedzialności i interfejsy

| Moduł / Plik | Klasa | Odpowiedzialność | Plik testów |
| :--- | :--- | :--- | :--- |
| `calculator/parser.py` | `InputParser` | Walidacja cyfr i zamiana wejścia tekstowego na `int` | `tests/test_parser.py` |
| `calculator/engine.py` | `ArithmeticEngine` | Podstawowe operacje arytmetyczne na liczbach całkowitych | `tests/test_engine.py` |
| `calculator/converter.py` | `BaseConverter` | Przeliczanie liczb między `HEX`, `DEC`, `OCT`, `BIN` (z U2) | `tests/test_converter.py` |
| `calculator/bitwise.py` | `BitwiseOperations` | Operacje bitowe `AND`, `OR`, `XOR`, `NOT`, `Lsh`, `Rsh` | `tests/test_bitwise.py` |
| `calculator/calc.py` | `ProgrammerCalculator` | Łączy moduły, przechowuje aktualny system, rozmiar słowa i wynik | `tests/test_calc.py` |

### Interfejsy publiczne

**`InputParser` (`calculator/parser.py`)**
- `is_valid(text: str, base: str) -> bool` — sprawdza, czy znaki są dozwolone w systemie (`HEX`, `DEC`, `OCT`, `BIN`).
- `parse(text: str, base: str) -> int` — zamienia napis na liczbę całkowitą (rzuca `ValueError` dla błędnych znaków).

**`ArithmeticEngine` (`calculator/engine.py`)**
- `add(a: int, b: int) -> int` — dodawanie.
- `subtract(a: int, b: int) -> int` — odejmowanie.
- `multiply(a: int, b: int) -> int` — mnożenie.
- `divide(a: int, b: int) -> int` — dzielenie całkowite z obcięciem w stronę zera (rzuca `ZeroDivisionError` dla `b == 0`).
- `modulo(a: int, b: int) -> int` — reszta z dzielenia (rzuca `ZeroDivisionError` dla `b == 0`).
- `negate(a: int) -> int` — zmiana znaku (`+/-`).

**`BaseConverter` (`calculator/converter.py`)**
- `to_base(value: int, base: str, bits: int = 64) -> str` — konwertuje liczbę `int` (w tym ujemną w U2) na napis w systemie `HEX`, `DEC`, `OCT` lub `BIN`.
- `from_base(text: str, base: str, bits: int = 64) -> int` — konwertuje napis w podanym systemie na liczbę `int` ze znakiem (U2).

**`BitwiseOperations` (`calculator/bitwise.py`)**
- `bit_and(a: int, b: int, bits: int = 64) -> int` — bitowe `AND`.
- `bit_or(a: int, b: int, bits: int = 64) -> int` — bitowe `OR`.
- `bit_xor(a: int, b: int, bits: int = 64) -> int` — bitowe `XOR`.
- `bit_not(a: int, bits: int = 64) -> int` — negacja bitowa `NOT` w ramach `bits` bitów.
- `lsh(a: int, shift: int, bits: int = 64) -> int` — przesunięcie w lewo z obcięciem do `bits` bitów.
- `rsh(a: int, shift: int, bits: int = 64) -> int` — przesunięcie arytmetyczne w prawo (zachowuje znak).

**`ProgrammerCalculator` (`calculator/calc.py`)**
- Pola stanu: `base` (domyślnie `"DEC"`), `word_size` (domyślnie `64` — `QWORD`; dostępne: `64`, `32`, `16`, `8`), `value` (domyślnie `0`), `history` (`list[str]`).
- Metody: `set_base(base)`, `set_word_size(bits)`, `get_display()`, `clear()`, oraz delegacja operacji arytmetycznych i bitowych.

---

## 3. Decyzje architektoniczne

1. **Reprezentacja wewnętrzna:** obliczenia działają na liczbach całkowitych (`int`) w kodzie U2; domyślny rozmiar słowa to `QWORD` (64 bity).
2. **Obsługa błędów:** używamy standardowych wyjątków Pythona — `ZeroDivisionError` dla dzielenia/modulo przez zero (z czytelnym komunikatem, np. `"Nie można dzielić przez zero"` / `"Wynik jest niezdefiniowany"`) oraz `ValueError` dla niepoprawnych danych wejściowych.
3. **Dzielenie całkowite:** obcinamy część ułamkową w stronę zera (np. `-7 / 2 == -3`, zgodnie z kalkulatorem Windows), używając arytmetyki całkowitoliczbowej zamiast `float`, aby nie tracić precyzji na liczbach 64-bitowych.
4. **Rozmiar słowa i przepełnienie:** zmniejszenie rozmiaru słowa (`QWORD` → `DWORD` → `WORD` → `BYTE`) oraz przepełnienie obcinają starsze bity bez rzucania błędu (np. `256` w `DWORD` → `0` w `BYTE`).
5. **Niezależność modułów i TDD:** każdy z 4 modułów jest bezstanowy i testowany osobno w `pytest`, a implementacja postępuje zgodnie z priorytetami z `backlog.md` (`Must-have` → `Should-have` → `Could-have`).
