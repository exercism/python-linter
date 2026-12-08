from random import randbytes


def square(number):#2^x-1
    if number not in range (0,65):
        raise ValueError("square must be between 1 and 64")
    power = number - 1
    return (number**power)


def total():
    total_board = 2**64
    return (total_board - 1)
