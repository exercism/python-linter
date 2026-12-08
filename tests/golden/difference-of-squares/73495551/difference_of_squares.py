SQUARE = 2


def square_of_sum(number):
    return sum([num for num in range(1, number + 1)]) ** SQUARE


def sum_of_squares(number):
    return sum([num ** SQUARE for num in range(1, number + 1)])


def difference_of_squares(number):
    return square_of_sum(number) - sum_of_squares(number)
