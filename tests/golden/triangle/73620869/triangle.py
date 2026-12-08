def equilateral(sides):
    a = sides[0]
    b = sides[1]
    c = sides[2]
    if a == 0 or b == 0 or c == 0:
        return False
    if a + b >= c and b + c >=a and a + c >= b:
        if a == b:
            if b == c:
                return True
        else:
            return False
    else:
        return False


def isosceles(sides):
    a = sides[0]
    b = sides[1]
    c = sides[2]
    if a == 0 or b == 0 or c == 0:
        return False
    if a + b >= c and b + c >=a and a + c >= b:
        if a == b:
            return True
        elif b == c:
            return True
        elif c == a:
            return True
        else:
            return False
    else:
        return False


def scalene(sides):
    a = sides[0]
    b = sides[1]
    c = sides[2]
    if a == 0 or b == 0 or c == 0:
        return False
    if a + b >= c and b + c >=a and a + c >= b:
        if a == b:
            return False
        elif b == c:
            return False
        elif c == a:
            return False
        else:
            return True
    else:
        return False
