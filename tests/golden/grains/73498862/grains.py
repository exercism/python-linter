"""
Chess problem in calculating grains
"""
def square(number):
    """
    Here we calculate the the number of grains the servent gets at a given square. 
    Parameters:
        number (int): whole number
    Returns:
        int: The grains at a given square, calculated based on the 'number'

        Function that takes a number as input, checks if it is between 1 and 64, then apply exponential function. 
        If the number is not what we plan for, raise an error.
    """
    square_number = range(1,65)
    if number not in square_number:
        raise ValueError("square must be between 1 and 64") 
    if number in square_number:
        return pow(2, (number - 1))
    else: return none



def total():
    """
    Takes the total of grains obtained from 64 squares.

    Parameters:
        Calls square function
    Returns:
        sum(int): the total sum of each squares, from 1 to 64.
    """
    return sum (square(number) for number in range(1, 65))
    
"""
Mistakes:

def square(number):
    square_number = range(1,65)
    if number not in square_number:
        raise ValueError("square must be between 1 and 64") 
    if number in square_number:
        return pow(2, (number - 1))



def total():
    return number += for square(number) in range (1, 64)

assigned a return in this way: return number += for square(number) in range (1, 64) so got an invalid syntax. 

googled why the mistake came up and saw I need to use sum function. It worked out, and took very less time than the last one. Big win
"""