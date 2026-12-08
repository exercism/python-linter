'''
Calculates the number of grains on the chessboard per the story that every square doubles the number of rice grains on the chessboard
'''

def square(number):
    '''
    Calculates the number of rice grains on any specific square on the chessboard.

    Args:
        number (int): A number between 1 and 64 

    Raises:
        ValueError: square must be between 1 and 64
    '''
    if 1 > number or number > 64:
        raise ValueError("square must be between 1 and 64")
    return 2 ** (number - 1)

def total():
    '''
    Calculates the total number of rice grains on the board
    '''
    return 2 ** 64 - 1