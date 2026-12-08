""" Function for the prince dilemma"""


def square(number):
    """ Found the amount of wheat on a specific square

    Parameters:
        number (int): The chosen square of the chessboard

    Returns:
        int: the amount of wheat on the chosen square

    Function that represents the prince dilemma, picking a 
    square between 1 and 64, and returning the amount of
    wheat on the chosen square. Square 1 is 1 wheat,
    and each square is previous square's amount of wheat * 2.
    """
    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")
    try:
        wheat = 1
        result = 0
        for _ in range(1, number + 1):
            result = wheat
            wheat *= 2
    except ValueError as errormessage:
        print(ErrorMessage)
    return result


def total():
    """ Function that returns the maximum amount of wheat possible
    on the chessboard

    Parameters:
        None
    Returns:
        int: The maximum amount of wheat possible on the chessboard

    Function that returns the maximum amount of wheat in the prince
    dilemma.
    """

    total = 64
    wheat = 1
    number = 0
    for number in range(1, total + 1):
        wheat *= 2
    return wheat - 1