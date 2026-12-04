class ArithmeticEngine:
    def add(self, a: int, b: int) -> int:
            return a + b

    def subtract(self, a: int, b: int) -> int:
                return a - b
    
    def multiply(self, a: int, b: int) -> int:
                    return a * b

    def divide(self, a: int, b: int) -> int:
            if b == 0:
                if a == 0:
                    raise ZeroDivisionError("Wynik jest niezdefiniowany")
                raise ZeroDivisionError("Nie można dzielić przez zero")
            quotient = abs(a) // abs(b)
            return -quotient if (a < 0) ^ (b < 0) else quotient