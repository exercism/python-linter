"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2
   


def bake_time_remaining(elapsed_bake_time):

    """Calculate the remaining bake time.
Parameters:
elapsed_bake_time(int): Time the lasagna has been baking in the oven.

Returns:
int: The total time (in minutes ) remaining that the lasagna needs to bake. """
    return EXPECTED_BAKE_TIME - elapsed_bake_time
    
"""Function that takes the actual minutes the lasagna has been in the oven as
an argument and returns how many minutes the lasagna still needs to bake
based on the `EXPECTED_BAKE_TIME`."""
...







def preparation_time_in_minutes(number_of_layers):
    """Calculate the time it take to prepare all layers of lasagna.
Parameters: 
number_of_layers(int): The number of layers in the lasagna

Returns: 
int: The total time (in minutes) to prepare the lasagna depending on how many layers it is."""

    return number_of_layers * PREPARATION_TIME

"""This function takes one integer representing the number of lasagna layers and multiplies it
by the constant that represents the estimated prep time (Preparation_TIME). It calculates the total time
preparation for the lasagna should take."""
...

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the elapsed cooking time.
Parameters:
number_of_layers (int): The number of layers in the lasagna.
elapsed_bake_time (int): Time the lasagna has been baking in the oven.
    
Returns:
int: The total time elapsed (in minutes) preparing and baking."""
    
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time

"""This function takes two integers representing the number of lasagna 
layers and the time already spent baking the lasagna. It calculates 
the total elapsed minutes spent cooking (preparing + baking)."""
...

