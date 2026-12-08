



EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2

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
    time_remaining = EXPECTED_BAKE_TIME - elapsed_bake_time
    
    return time_remaining
    bake_time_remaining(30)
    
    
    
    

    
def preparation_time_in_minutes(number_of_layers):
    """Calculate the preparation  of layers time

    Parameters:
    number_of_layers (int): The number of layers to do 

    Returns:
        int: The total time to do layers 

    This functions takes one interger representing the number of lasagna
    layers. It calculates the total time to take for the preparation 
    
    """
    layers_preparation = number_of_layers * PREPARATION_TIME
    return layers_preparation
preparation_time_in_minutes(2)




def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the elapsed cooking time.
    
    Parameters:
        number_of_layers (int): The number of layers in the lasagna.
        elapsed_bake_time (int): Time the lasagna has been baking in the oven.
    
    Returns:
        int: The total time elapsed (in minutes) preparing and baking.

    This function takes two integers representing the number of lasagna 
    layers and the time already spent baking the lasagna. It calculates 
    the total elapsed minutes spent cooking (preparing + baking).
    
    """
    elapsed_time = preparation_time_in_minutes(number_of_layers)  + elapsed_bake_time
    
    return elapsed_time 
    elapsed_time_in_minutes(preparation_time_in_minutes() , bake_time_remaining() )
    
    




# TODO (student): Remember to go back and add docstrings to all your functions
#  (you can copy and then alter the one from bake_time_remaining.)
