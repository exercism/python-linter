import math


class ComplexNumber:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    @staticmethod
    def _as_complex(value):
        if isinstance(value, ComplexNumber):
            return value
        if isinstance(value, (int, float)):
            return ComplexNumber(value, 0)
        return None

    def __eq__(self, other):
        other_complex = self._as_complex(other)
        if other_complex is None:
            return NotImplemented
        return math.isclose(self.real, other_complex.real) and math.isclose(
            self.imaginary, other_complex.imaginary
        )

    def __add__(self, other):
        other_complex = self._as_complex(other)
        if other_complex is None:
            return NotImplemented
        return ComplexNumber(
            self.real + other_complex.real,
            self.imaginary + other_complex.imaginary,
        )

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        other_complex = self._as_complex(other)
        if other_complex is None:
            return NotImplemented
        return ComplexNumber(
            self.real - other_complex.real,
            self.imaginary - other_complex.imaginary,
        )

    def __rsub__(self, other):
        other_complex = self._as_complex(other)
        if other_complex is None:
            return NotImplemented
        return other_complex - self

    def __mul__(self, other):
        other_complex = self._as_complex(other)
        if other_complex is None:
            return NotImplemented
        a, b = self.real, self.imaginary
        c, d = other_complex.real, other_complex.imaginary
        return ComplexNumber(a * c - b * d, b * c + a * d)

    def __rmul__(self, other):
        return self.__mul__(other)

    def __truediv__(self, other):
        other_complex = self._as_complex(other)
        if other_complex is None:
            return NotImplemented
        a, b = self.real, self.imaginary
        c, d = other_complex.real, other_complex.imaginary
        denom = c * c + d * d
        return ComplexNumber(
            (a * c + b * d) / denom,
            (b * c - a * d) / denom,
        )

    def __rtruediv__(self, other):
        other_complex = self._as_complex(other)
        if other_complex is None:
            return NotImplemented
        return other_complex / self

    def __abs__(self):
        return math.hypot(self.real, self.imaginary)

    def conjugate(self):
        return ComplexNumber(self.real, -self.imaginary)

    def exp(self):
        exp_real = math.exp(self.real)
        return ComplexNumber(
            exp_real * math.cos(self.imaginary),
            exp_real * math.sin(self.imaginary),
        )