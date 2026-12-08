
import math


class ComplexNumber:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    def _convert(self, other):
        if isinstance(other, ComplexNumber):
            return other
        return ComplexNumber(other, 0)

    def __eq__(self, other):
        if not isinstance(other, ComplexNumber):
            return NotImplemented

        return (
            self.real == other.real
            and self.imaginary == other.imaginary
        )

    def __add__(self, other):
        other = self._convert(other)

        return ComplexNumber(
            self.real + other.real,
            self.imaginary + other.imaginary
        )

    def __radd__(self, other):
        return self + other

    def __sub__(self, other):
        other = self._convert(other)

        return ComplexNumber(
            self.real - other.real,
            self.imaginary - other.imaginary
        )

    def __rsub__(self, other):
        other = self._convert(other)
        return other - self

    def __mul__(self, other):
        other = self._convert(other)

        return ComplexNumber(
            self.real * other.real - self.imaginary * other.imaginary,
            self.real * other.imaginary + self.imaginary * other.real
        )

    def __rmul__(self, other):
        return self * other

    def __truediv__(self, other):
        other = self._convert(other)

        denominator = other.real ** 2 + other.imaginary ** 2

        return ComplexNumber(
            (self.real * other.real + self.imaginary * other.imaginary)
            / denominator,
            (self.imaginary * other.real - self.real * other.imaginary)
            / denominator
        )

    def __rtruediv__(self, other):
        other = self._convert(other)
        return other / self

    def __abs__(self):
        return math.sqrt(
            self.real ** 2 + self.imaginary ** 2
        )

    def conjugate(self):
        return ComplexNumber(
            self.real,
            -self.imaginary
        )

    def exp(self):
        magnitude = math.exp(self.real)

        return ComplexNumber(
            magnitude * math.cos(self.imaginary),
            magnitude * math.sin(self.imaginary)
        )
