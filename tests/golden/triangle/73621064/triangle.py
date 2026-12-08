def equilateral(sides):
    a,b,c = sorted(sides)
    return (a == b == c != 0) 


def isosceles(sides):
    a,b,c = sorted(sides)
    return (a == b or b == c or c == a) and (a + b >= c and b + c >= a and a + c >= b)

def scalene(sides):
    a,b,c = sorted(sides)
    return (a != b != c) and (a + b >= c and b + c >= a and a + c >= b)
