"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""

from threading import excepthook


EXPECTED_BAKE_TIME = 40
PREPERATION_TIME = 2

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
print(bake_time_remaining.__doc__)


def PREPERATION_TIME_IN_MINUTES(number_of_layers):
    """Calculate the preperation time in minutes.

    Parameters:
        number of layers (int): Numbers of layers in the lasagna.
        preperation time (int): preperation time for each layer

    Returns:
        int: How long it will take to prepare the lasagna (in minutes) derived from 'PREPERATION_TIME'

    Function that takes the number of layers the lasagna has as
    an argument and returns how many minutes the lasagna need to be prepared based on the 'PREPERATION_TIME'.
    """
    return number_of_layers * PREPERATION_TIME
print(PREPERATION_TIME_IN_MINUTES.__doc__)

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the time elapsed.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.
        number_of_layers (int): Numbers of layers in the lasagna.

    Returns:
        int: The amount of time that has passed derived from 'PREPERATION_TIME_IN_MINUTES' and 'ELAPSED_BAKE_TIME'.

    Function that takes the actual minutes that have elapsed while baking as
    an argument and returns how many minutes has elapsed based on 'PREPERATION_TIME_IN_MINUTES`.
    """
    return number_of_layers * PREPERATION_TIME + elapsed_bake_time
print(elapsed_time_in_minutes.__doc__)
