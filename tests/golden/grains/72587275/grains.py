def square(number):
    global TOTAL
    if number <= 0 or number > 64:
        raise ValueError("square must be between 1 and 64")
    on_here = 1
    if number == 1:
        return on_here
    else:
        for i in range(number):
            if i != 0:
                on_here *= 2
        return on_here


def total():
    return (2 ** 64) - 1
