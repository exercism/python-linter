def equilateral(sides: list[int | float]) -> bool:
    # if sides[0] == sides[1] and sides[1] == sides[2]:
    if sides[0] > 0 and sides[0] == sides[1] == sides[2]:
        return True

    return False


def isosceles(sides):
    # if (sides[0] + sides[1] > sides[2]) and (sides[0] + sides[2] > sides[1]) and
    if (
        sides[0] > 0
        and sides[1] > 0
        and sides[2] > 0
        and sides[0] == sides[1]
        or sides[1] == sides[2]
        or sides[0] == sides[2]
    ):
        return True

    # if (sides[0] + sides[1] > sides[2]) and (sides[0] + sides[2] > sides[1]):
    #    return True

    else:
        return False


def scalene(sides):
    if (
        (sides[0] + sides[1] > sides[2])
        and (sides[0] + sides[2] > sides[1])
        and sides[0] != sides[1] != sides[2]
    ):
        return True
    else:
        return False
