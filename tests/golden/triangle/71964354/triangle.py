def equilateral(sides):
    a,b,c = sides 
    if a > 1 and b > 1 and c > 1:
        return a == b == c
    return False

sides = (2,2,2)

print (equilateral(sides))


def isosceles(sides):
    sides = (a,b,c)
    return a==b or b==c or a==c

print (isosceles(sides))


def scalene(sides):
    sides = (a,b,c)
    return a != b and b != c

print (scalene(1,2,3))

sides = (a,b,c)