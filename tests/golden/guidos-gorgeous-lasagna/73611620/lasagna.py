"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""

EXPECTED_BAKE_TIME = 40
NUMBER_OF_LAYERS = 4
def elapsed_bake_time():
    number = (1, 2, 3)
    print("number")

def bake_time_remaining(elapsed_bake_time):
    """Calculate the bake time remaining.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """
    return EXPECTED_BAKE_TIME - elapsed_bake_time
    
def preparation_time_in_minutes(NUMBER_OF_LAYERS):
    """Determines how much time you have to spend on preparing the lasagna depending on the number of layers you plan to make"""
    return 2 * NUMBER_OF_LAYERS

def elapsed_time_in_minutes(NUMBER_OF_LAYERS, elapsed_bake_time):
    """Calculates for you the amount of time that has passed since you began preparing the lasagna, until ELAPSED_BAKE_TIME"""
    return 2 * NUMBER_OF_LAYERS + elapsed_bake_time









