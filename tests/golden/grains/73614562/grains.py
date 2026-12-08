def square(number: int) -> int:
    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")

    total = 1
    for i in range(2, number + 1):
        total *= 2

    return total


def total():
    total = 0
    for i in range(1, 65):
        total += square(i)

    return total
