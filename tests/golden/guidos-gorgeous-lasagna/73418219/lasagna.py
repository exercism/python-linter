def print_python_version():
    print(sys.version)

NUMBER = 3
print(NUMBER + 2)

EXPECTED_BAKE_TIME = 40

def bake_time_remaining(num):
    """Calculates the remaining oven time.
    
    Parameters:
        num (int): base number.
    
    Returns:
        int: return the bake time remaining.

    This function returns the remaining oven time.
    """
    return EXPECTED_BAKE_TIME - num

def preparation_time_in_minutes(number_of_layers):
    """Calculate the preparation time in minutes based on the number of layers.

    Args:
        number_of_layers (int): Number of layers added to the dish.

    Returns:
        int: Total preparation time in minutes (2 minutes per layer).
    """
    response = number_of_layers * 2
    return response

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
    response = elapsed_bake_time + (preparation_time_in_minutes(number_of_layers))  
    return response
        