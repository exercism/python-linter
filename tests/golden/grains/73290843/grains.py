number_of_case_in_échiquier = 64


def square(number):
    if 1 > number or 64 < number :
        raise ValueError("square must be between 1 and 64")
    return 2 ** (number - 1)


def total():
    return square(number_of_case_in_échiquier) * 2 - 1
