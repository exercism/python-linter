"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


#TODO (student): define your EXPECTED_BAKE_TIME (required) and PREPARATION_TIME (optional) constants below.


EXPECTED_BAKE_TIME = 40

PREPARATION_TIME = 15

#TODO (student): Remove 'pass' and complete the 'bake_time_remaining()' function below.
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


    




#TODO (student): Define the 'preparation_time_in_minutes()' function below.
# To avoid the use of magic numbers (see: https://en.wikipedia.org/wiki/Magic_number_(programming)), you should define a PREPARATION_TIME constant.
# You can do that on the line below the 'EXPECTED_BAKE_TIME' constant.
# This will make it easier to do calculations, and make changes to your code.

def preparation_time_in_minutes(number_of_layers):
    """Caclulate the amount of time it takes to prepare lasagna. 

    Parameters: 
        number_of_layers (int): The number of layers that are in the lasagna.
    Returns: 
        int: The total time it took in minutes to prepare the lasagna. 
    This function takes two integers, one number is the number of layers that are in the lasagna, the other number is the amount of time it         takes to create each layer. It calculates the total amount of time it takes to prepare the lasagna before cooking it.  
    """
    ...
    ...
    ...
    ...

    return 2 * number_of_layers
    
#TODO (student): define the 'elapsed_time_in_minutes()' function below.

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate elapsed time for prep and cooking time. 

    Parameters: 
        number_of_layers (int): The number of layers that are in the lasagna.
        elapsed_bake_time (int): The amount of time it took to bake the lasagna. 
    Returns: 
        int: The total time it took to prepare and cook the lasagna. 
    The function takes two integers, one number represents the number of layers which can then be used to find the amount of preparation time       required. The second number is the elapsed baking time which is the amount of time it takes to bake the lasagna. Calculating the two values     together provides the total time for preparing and baking the lasagna. 
    """
    ...
    ...
    ...
    ...

    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time
    

# TODO (student): Remember to go back and add docstrings to all your functions
#  (you can copy and then alter the one from bake_time_remaining.)
