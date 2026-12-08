def equilateral(sides):
    a, b, c = sides
    def properties(a,b,c):
        if (a + b >= c and b + c >= a and a + c >= b and a != 0 and b != 0 and c != 0):
            return True
        else:
            return False
    if (properties(a,b,c) == True and a == c and b == c and c != 0):
        return True
    else:
        return False


def isosceles(sides):
    a, b, c = sides
    def properties(a,b,c):
        if (a + b >= c and b + c >= a and a + c >= b and a != 0 and b != 0 and c != 0):
            return True
        else:
            return False
    if (properties(a,b,c) == True and (a == b or a == c or b == c or equilateral(sides) == True)):
        return True
    else:
        return False


def scalene(sides):
    a,b,c = sides
    def properties(a,b,c):
        if (a + b >= c and b + c >= a and a + c >= b and a != 0 and b != 0 and c != 0):
            return True
        else:
            return False
    if (properties(a,b,c) == True and a != b and a != c and b != c):
        return True
    else:
        return False
