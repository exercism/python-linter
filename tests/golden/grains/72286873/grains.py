def square(number):
    global t

    if not (1 <= number <= 64):
        raise ValueError("square must be between 1 and 64")

    ret = 1
    for i in range(number-1):
        ret *= 2

    return ret


def total():
    return 18446744073709551615
