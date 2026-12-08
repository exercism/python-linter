"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


EXPECTED_BAKE_TIME=40
def preparation_time_in_minutes(number_of_layers):
    """Calculate the preparation time in minutes."""
    preparation_time_in_minutes=2*(number_of_layers)
    return preparation_time_in_minutes
elapsed_time_in_minutes=30
#TODO (student): Remove 'pass' and complete the 'bake_time_remaining()' function below.
def bake_time_remaining(elapsed_time_in_minutes):
    """Calculate the remaining bake time."""
    
    
    remaining_bake_time=(EXPECTED_BAKE_TIME)-(elapsed_time_in_minutes)

    return remaining_bake_time
    

    




#TODO (student): Define the 'preparation_time_in_minutes()' function below.
# To avoid the use of magic numbers (see: https://en.wikipedia.org/wiki/Magic_number_(programming)), you should define a PREPARATION_TIME constant.
# You can do that on the line below the 'EXPECTED_BAKE_TIME' constant.
# This will make it easier to do calculations, and make changes to your code.



#TODO (student): define the 'elapsed_time_in_minutes()' function below.
def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the elapsed time in minutes."""
    elapsed_time_in_minutes=preparation_time_in_minutes(number_of_layers)+elapsed_bake_time
    return elapsed_time_in_minutes

# TODO (student): Remember to go back and add docstrings to all your functions
#  (you can copy and then alter the one from bake_time_remaining.)
