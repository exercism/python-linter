
import math


class Rational:
    def __init__(self, numer, denom):
        if denom == 0:
            raise ZeroDivisionError("Denominator cannot be zero")

        # Keep the denominator positive.
        if denom < 0:
            numer = -numer
            denom = -denom

        # Reduce to lowest terms.
        gcd = math.gcd(numer, denom)

        self.numer = numer // gcd
        self.denom = denom // gcd

    def __eq__(self, other):
        return (
            self.numer == other.numer
            and self.denom == other.denom
        )

    def __repr__(self):
        return f'{self.numer}/{self.denom}'

    def __add__(self, other):
        numer = self.numer * other.denom + other.numer * self.denom
        denom = self.denom * other.denom
        return Rational(numer, denom)

    def __sub__(self, other):
        numer = self.numer * other.denom - other.numer * self.denom
        denom = self.denom * other.denom
        return Rational(numer, denom)

    def __mul__(self, other):
        numer = self.numer * other.numer
        denom = self.denom * other.denom
        return Rational(numer, denom)

    def __truediv__(self, other):
        if other.numer == 0:
            raise ZeroDivisionError("Cannot divide by zero")

        numer = self.numer * other.denom
        denom = self.denom * other.numer
        return Rational(numer, denom)

    def __abs__(self):
        return Rational(abs(self.numer), self.denom)

    def __pow__(self, power):
        if isinstance(power, int):
            if power >= 0:
                return Rational(
                    self.numer ** power,
                    self.denom ** power
                )

            if self.numer == 0:
                raise ZeroDivisionError("Zero cannot have a negative power")

            return Rational(
                self.denom ** (-power),
                self.numer ** (-power)
            )

        # Rational number raised to a floating-point power.
        return (self.numer / self.denom) ** power

    def __rpow__(self, base):
        # Real number raised to a rational power.
        return base ** (self.numer / self.denom)
