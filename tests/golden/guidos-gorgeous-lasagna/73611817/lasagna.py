EXPECTED_BAKE_TIME = 40;
PREPARATION_TIME = 2;
print(EXPECTED_BAKE_TIME)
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
def preparation_time_in_minutes(number_of_layers):
    
    """Calculate the bake time remaining.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    
    """

    return PREPARATION_TIME * number_of_layers
print(preparation_time_in_minutes.__doc__)
def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):    
    """Calculate the elapsed time remaining.

    Parameters:
        number_of_layers (int): No of layers
        elapsed_bake_time (int):The baking time already elapsed.
    Returns:
        int: The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    
    """

    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time
print(preparation_time_in_minutes.__doc__)