from __future__ import annotations

import math


class ComplexNumber:
    def __init__(self, real: float, imaginary: float) -> None:
        self.real = real
        self.imaginary = imaginary

    def __eq__(self, other: object) -> bool:
        if isinstance(other, ComplexNumber):
            return math.isclose(self.real, other.real) and math.isclose(
                self.imaginary, other.imaginary
            )
        if isinstance(other, (int, float)):
            return math.isclose(self.real, other) and math.isclose(self.imaginary, 0.0)
        return NotImplemented

    def _to_complex(self, other: ComplexNumber | int | float) -> ComplexNumber:
        if isinstance(other, ComplexNumber):
            return other
        if isinstance(other, (int, float)):
            return ComplexNumber(other, 0.0)
        raise TypeError("Unsupported operand type")

    def __add__(self, other: ComplexNumber | int | float) -> ComplexNumber:
        o = self._to_complex(other)
        return ComplexNumber(self.real + o.real, self.imaginary + o.imaginary)

    def __radd__(self, other: int | float) -> ComplexNumber:
        return self.__add__(other)

    def __sub__(self, other: ComplexNumber | int | float) -> ComplexNumber:
        o = self._to_complex(other)
        return ComplexNumber(self.real - o.real, self.imaginary - o.imaginary)

    def __rsub__(self, other: int | float) -> ComplexNumber:
        o = self._to_complex(other)
        return ComplexNumber(o.real - self.real, o.imaginary - self.imaginary)

    def __mul__(self, other: ComplexNumber | int | float) -> ComplexNumber:
        o = self._to_complex(other)
        real = self.real * o.real - self.imaginary * o.imaginary
        imag = self.imaginary * o.real + self.real * o.imaginary
        return ComplexNumber(real, imag)

    def __rmul__(self, other: int | float) -> ComplexNumber:
        return self.__mul__(other)

    def __truediv__(self, other: ComplexNumber | int | float) -> ComplexNumber:
        o = self._to_complex(other)
        denom = o.real ** 2 + o.imaginary ** 2
        if denom == 0:
            raise ZeroDivisionError("Division by zero")
        real = (self.real * o.real + self.imaginary * o.imaginary) / denom
        imag = (self.imaginary * o.real - self.real * o.imaginary) / denom
        return ComplexNumber(real, imag)

    def __rtruediv__(self, other: int | float) -> ComplexNumber:
        return self._to_complex(other).__truediv__(self)

    def __abs__(self) -> float:
        return math.hypot(self.real, self.imaginary)

    def conjugate(self) -> ComplexNumber:
        return ComplexNumber(self.real, -self.imaginary)

    def exp(self) -> ComplexNumber:
        ea = math.exp(self.real)
        return ComplexNumber(ea * math.cos(self.imaginary), ea * math.sin(self.imaginary))