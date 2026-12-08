import math

"""
An implementation of various mathematical operations supporting complex numbers.
"""

class ComplexNumber:
    """
    An implementation of various mathematical operations supporting complex numbers.
    """
    def __init__(self, real, imaginary):
        """
        Initializes a complex number with a real and imaginary component.
        """
        self.real = real
        self.imaginary = imaginary

    def __eq__(self, other):
        """
        Checks if two complex numbers are equal.
        """
        return self.real == other.real and self.imaginary == other.imaginary

    def convert(self):
        """
        Converts an int or float into a complex number with an imaginary component of 0.
        """
        if type(self) in (int, float):
            return ComplexNumber(self, 0)
        else:
            return self

    def __add__(self, other):
        """
        Adds two numbers together, where the number on the left is complex and the one on the right is real or complex.
        """
        other = ComplexNumber.convert(other)
        return ComplexNumber(self.real + other.real, self.imaginary + other.imaginary)

    def __radd__(self, other):
        """
        Adds two numbers together, where the number on the right is complex and the one on the left is real.
        """
        other = ComplexNumber.convert(other)
        return ComplexNumber(self.real + other.real, self.imaginary + other.imaginary)

    def __mul__(self, other):
        """
        Multiplies one number by another, where the number on the left is complex and the one on the right is real or complex.
        """
        other = ComplexNumber.convert(other)
        return ComplexNumber(self.real * other.real - self.imaginary * other.imaginary, self.imaginary * other.real + self.real * other.imaginary)

    def __rmul__(self, other):
        """
        Multiplies one number by another, where the number on the right is complex and the one on the left is real.
        """
        other = ComplexNumber.convert(other)
        return ComplexNumber(self.real * other.real - self.imaginary * other.imaginary, self.imaginary * other.real + self.real * other.imaginary)

    def __sub__(self, other):
        """
        Subtracts one number from another, where the number on the left is complex and the one on the right is real or complex.
        """
        other = ComplexNumber.convert(other)
        return ComplexNumber(self.real - other.real, self.imaginary - other.imaginary)

    def __rsub__(self, other):
        """
        Subtracts one number from another, where the number on the right is complex and the one on the left is real.
        """
        other = ComplexNumber.convert(other)
        return ComplexNumber(other.real - self.real, other.imaginary - self.imaginary)

    def __truediv__(self, other):
        """
        Divides one number by another, where the number on the left is complex and the one on the right is real or complex.
        """
        self = ComplexNumber.convert(self)
        other = ComplexNumber.convert(other)
        return ComplexNumber((self.real * other.real + self.imaginary * other.imaginary) / (other.real ** 2 + other.imaginary ** 2), (self.imaginary * other.real - self.real * other.imaginary) / (other.real ** 2 + other.imaginary ** 2))

    def __rtruediv__(self, other):
        """
        Divides one number by another, where the number on the right is complex and the one on the left is real.
        """
        self = ComplexNumber.convert(self)
        other = ComplexNumber.convert(other)
        return ComplexNumber((other.real * self.real + other.imaginary * self.imaginary) / (self.real ** 2 + self.imaginary ** 2), (other.imaginary * self.real - other.real * self.imaginary) / (self.real ** 2 + self.imaginary ** 2))

    def __abs__(self):
        """
        Returns the absolute value of a complex number.
        """
        return (self.real ** 2 + self.imaginary ** 2) ** (1/2)

    def conjugate(self):
        """
        Returns the conjugate of a complex number.
        """
        return ComplexNumber(self.real, -self.imaginary)

    def exp(self):
        """
        Returns the exponentiation of e to a complex number.
        """
        return (math.e ** self.real) * (math.cos(self.imaginary) + ComplexNumber(0, 1) * math.sin(self.imaginary))