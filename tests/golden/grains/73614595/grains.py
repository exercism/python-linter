def square(number: int) -> int:
    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")

    grains = 1
    for _ in range(2, number + 1):
        grains *= 2

    return grains


def total():
    total = 0
    for i in range(1, 65):
        total += square(i)

    return total
