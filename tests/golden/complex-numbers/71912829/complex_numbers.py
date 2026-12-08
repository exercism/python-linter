import math

class ComplexNumber:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary
        pass

    def __eq__(self, other):
        if not isinstance(other,(ComplexNumber,int,float)):
            return False
        if not isinstance(other,ComplexNumber):
            other = ComplexNumber(other,0)
        if self.real == other.real and self.imaginary == other.imaginary:
            return True
        return False

    def __hash__(self, other):
        return hash(self)

    def __add__(self, other):
        if not isinstance(other,ComplexNumber):
            other = ComplexNumber(other,0)
        return ComplexNumber(self.real + other.real, self.imaginary + other.imaginary)

    def __radd__(self, other):
        return self + other
        
    def __mul__(self, other):
        if not isinstance(other,ComplexNumber):
            other = ComplexNumber(other,0)
        return ComplexNumber(self.real * other.real - self.imaginary * other.imaginary, self.imaginary * other.real + self.real * other.imaginary)

    def __rmul__(self, other):
        return self * other
        
    def __sub__(self, other):
        if not isinstance(other,ComplexNumber):
            other = ComplexNumber(other,0)
        return ComplexNumber(self.real - other.real, self.imaginary - other.imaginary)

    def __rsub__(self, other):
        return ComplexNumber(other,0) - self
        
    def __truediv__(self, other):
        if not isinstance(other,ComplexNumber):
            other = ComplexNumber(other,0)
        return ComplexNumber((self.real * other.real + self.imaginary * other.imaginary) / (other.real **2 + other.imaginary **2), (self.imaginary * other.real - self.real * other.imaginary) / (other.real **2 + other.imaginary **2))
    
    def __rtruediv__(self,other):
        return ComplexNumber(other,0) / self
        
    def __abs__(self):
        return math.sqrt(self.real **2 + self.imaginary **2)

    def conjugate(self):
        return ComplexNumber(self.real, -self.imaginary)

    def exp(self):
        return ComplexNumber(math.exp(self.real)*math.cos(self.imaginary), math.exp(self.real)*math.sin(self.imaginary))
