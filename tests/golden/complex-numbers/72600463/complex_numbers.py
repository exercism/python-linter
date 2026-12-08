class ComplexNumber:
    def __init__(self, real, imaginary):
        pass

    def __eq__(self, other):
        pass

    def __add__(self, other):
        pass

    def __mul__(self, other):
        pass

    def __sub__(self, other):
        pass

    def __truediv__(self, other):
        pass

    def __abs__(self):
        pass

    def conjugate(self):
        pass

    def exp(self):
        pass
        import math


class ComplexNumber:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    def __eq__(self, other):
        if not isinstance(other, ComplexNumber):
            return NotImplemented
        return (
            self.real == other.real
            and self.imaginary == other.imaginary
        )

    def __add__(self, other):
        return ComplexNumber(
            self.real + other.real,
            self.imaginary + other.imaginary
        )

    def __mul__(self, other):
        return ComplexNumber(
            self.real * other.real - self.imaginary * other.imaginary,
            self.real * other.imaginary + self.imaginary * other.real
        )

    def __sub__(self, other):
        return ComplexNumber(
            self.real - other.real,
            self.imaginary - other.imaginary
        )

    def __truediv__(self, other):
        denominator = other.real ** 2 + other.imaginary ** 2

        if denominator == 0:
            raise ZeroDivisionError("division by zero")

        return ComplexNumber(
            (self.real * other.real + self.imaginary * other.imaginary)
            / denominator,
            (self.imaginary * other.real - self.real * other.imaginary)
            / denominator
        )

    def __abs__(self):
        return math.sqrt(self.real ** 2 + self.imaginary ** 2)

    def conjugate(self):
        return ComplexNumber(self.real, -self.imaginary)

    def exp(self):
        magnitude = math.exp(self.real)
        return ComplexNumber(
            magnitude * math.cos(self.imaginary),
            magnitude * math.sin(self.imaginary)
        )
import math


class ComplexNumber:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    def __eq__(self, other):
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)
        if not isinstance(other, ComplexNumber):
            return NotImplemented
        return (
            math.isclose(self.real, other.real, rel_tol=1e-9, abs_tol=1e-9)
            and math.isclose(
                self.imaginary, other.imaginary,
                rel_tol=1e-9, abs_tol=1e-9
            )
        )

    def __add__(self, other):
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)
        if not isinstance(other, ComplexNumber):
            return NotImplemented
        return ComplexNumber(
            self.real + other.real,
            self.imaginary + other.imaginary
        )

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)
        if not isinstance(other, ComplexNumber):
            return NotImplemented
        return ComplexNumber(
            self.real - other.real,
            self.imaginary - other.imaginary
        )

    def __rsub__(self, other):
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)
        if not isinstance(other, ComplexNumber):
            return NotImplemented
        return other.__sub__(self)

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)
        if not isinstance(other, ComplexNumber):
            return NotImplemented
        return ComplexNumber(
            self.real * other.real - self.imaginary * other.imaginary,
            self.real * other.imaginary + self.imaginary * other.real
        )

    def __rmul__(self, other):
        return self.__mul__(other)

    def __truediv__(self, other):
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)
        if not isinstance(other, ComplexNumber):
            return NotImplemented

        denominator = other.real ** 2 + other.imaginary ** 2

        if denominator == 0:
            raise ZeroDivisionError("division by zero")

        return ComplexNumber(
            (self.real * other.real +
             self.imaginary * other.imaginary) / denominator,
            (self.imaginary * other.real -
             self.real * other.imaginary) / denominator
        )

    def __rtruediv__(self, other):
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)
        if not isinstance(other, ComplexNumber):
            return NotImplemented
        return other.__truediv__(self)

    def __abs__(self):
        return math.sqrt(self.real ** 2 + self.imaginary ** 2)

    def conjugate(self):
        return ComplexNumber(self.real, -self.imaginary)

    def exp(self):
        magnitude = math.exp(self.real)
        return ComplexNumber(
            magnitude * math.cos(self.imaginary),
            magnitude * math.sin(self.imaginary)
        )