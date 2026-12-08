def is_triangle(sides):
    a, b, c = sorted(sides)
    # a is the smallest side and c is the largest
    return a > 0 and a + b > c


def equilateral(sides):
    return is_triangle(sides) and len(set(sides)) == 1


def isosceles(sides):
    return is_triangle(sides) and len(set(sides)) <= 2


def scalene(sides):
    return is_triangle(sides) and len(set(sides)) == 3


if __name__ == "__main__":
    sides = list(map(float, input("Enter three sides separated by spaces: ").split()))
    print("Equilateral:", equilateral(sides))
    print("Isosceles:", isosceles(sides))
    print("Scalene:", scalene(sides))