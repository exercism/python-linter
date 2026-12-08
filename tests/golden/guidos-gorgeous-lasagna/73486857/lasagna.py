EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2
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
    return EXPECTED_BAKE_TIME-elapsed_bake_time

def preparation_time_in_minutes(no_of_layers):
    """
    """
    return no_of_layers*PREPARATION_TIME
    
#TODO (student): define the 'elapsed_time_in_minutes()' function below.
def elapsed_time_in_minutes(no_of_layers, elapsed_bake_time):
    """
    """
    return elapsed_bake_time + preparation_time_in_minutes(no_of_layers)

# TODO (student): Remember to go back and add docstrings to all your functions
#  (you can copy and then alter the one from bake_time_remaining.)
