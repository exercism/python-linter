def square(number):
    try:
        if number <= 0 or number > 64:
            raise ValueError("square must be between 1 and 64")
        if number == 1:
            return 1
        else:
            return 2 ** (number-1)
    except ValueError:
        raise



def total():
    total = 0
    for i in range(1,65):
        total += square(i)
    return total