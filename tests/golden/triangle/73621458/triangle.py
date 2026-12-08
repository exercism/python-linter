def equilateral(sides):
    a = sides[0]
    b = sides[1]
    c = sides[2]
    if a <= 0 or b <= 0 or c <= 0:
        return not True
    else:
        if a == b and b == c and c==a:
            return True
        else:
            return not True


def isosceles(sides):
    a = sides[0]
    b = sides[1]
    c = sides[2]
    if a <= 0 or b <= 0 or c <= 0:
        return not True
    elif a + b <=c or b+c <= a or a+c <= b:
        return not True
    else:
        if a == b or b == c or c==a:
            return True    
        else:
            return not True


def scalene(sides):
    a = sides[0]
    b = sides[1]
    c = sides[2]
    if a <= 0 or b <= 0 or c <= 0:
        return not True
    elif a + b <=c or b+c <= a or a+c <= b:
        return not True
    else:
        if a != b and b != c and a != c: 
            return True
        else:
            return not True
