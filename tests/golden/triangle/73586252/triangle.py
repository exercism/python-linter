def equilateral(sides):
    a, b, c = sides
    if a > 0 and b > 0 and c > 0:
        return a == b == c
    else:
        return False


def isosceles(sides):
    a, b, c = sides
    if a > 0 and b > 0 and c > 0 and a + b >= c and a + c >= b and c + b >= a:
        if a == b or a == c or c == b:
            return True
        else:
            return False
    else:
        return False


def scalene(sides):
    a, b, c = sides
    if a > 0 and b > 0 and c > 0 and a + b >= c and a + c >= b and c + b >= a:
        if a != b and b != c and a != c:
            return True
        else: 
            return False
    else:
        return False
