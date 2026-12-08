def triangle_check(func):
    def wrapper(sides):
        for item in sides:
            if item <= 0:
                return False
        a,b,c = sides
        if a + b >= c and b + c >= a and a + c >= b:
            return func(sides)
        else:
            return False
    return wrapper

@triangle_check
def equilateral(sides):
    uniques = set(sides)
    return len(uniques) == 1

@triangle_check
def isosceles(sides):
    uniques = set(sides)
    return True if len(uniques) == 2 else equilateral(sides)

@triangle_check
def scalene(sides):
    uniques = set(sides)
    return True if len(uniques) == 3 else False


