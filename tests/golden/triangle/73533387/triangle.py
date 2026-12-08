def equilateral(sides):
    a = sides[0]
    b = sides[1]
    c = sides[2]
    if a == b and a == c and b == c and a>0:
        return True
    else:
        return False


def isosceles(sides):
    a = sides[0]
    b = sides[1]
    c = sides[2]
    if a <= 0 or b <= 0 or c <= 0 or (a + b <= c) or (a + c <= b) or (b + c <= a):
        return False
    elif a == b or b == c or a == c:
        return True
    else:
        return False

   
   
def scalene(sides):
    a = sides[0]
    b = sides[1]
    c = sides[2]
    if a <= 0 or b <= 0 or c <= 0 or (a + b <= c) or (a + c <= b) or (b + c <= a):
        return False
    if a != b and a != c and b != c:
        return True
    else:
        return False