

def equilateral(sides):
    a, b, c, = sides
    if a + b <= c or a+c<=b or b+c<=a or a <= 0 or b <= 0 or c <= 0:
        return False
    if a == b == c:
        return True
    return False


def isosceles(sides):
    a, b, c, = sides
    if a + b <= c or a+c<=b or b+c<=a or a <= 0 or b <= 0 or c <= 0:
        return False
    if a == b or a == c or b == c:
        return True
    return False


def scalene(sides):
    a, b, c, = sides
    if a + b <= c or a+c<=b or b+c<=a or a <= 0 or b <= 0 or c <= 0:
        return False
    if a == b or a == c or b == c:
        return False
    return True
