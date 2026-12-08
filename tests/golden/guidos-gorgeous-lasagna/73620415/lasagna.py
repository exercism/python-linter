EXPECTED_BAKE_TIME = 40
print(EXPECTED_BAKE_TIME)

def bake_time_remaining(elapsed_bake_time ):
    """Calculate the remaining baking time."""
    time_remanaining = EXPECTED_BAKE_TIME - elapsed_bake_time
    return time_remanaining 
print(bake_time_remaining(30))

def preparation_time_in_minutes(number_of_layers):
    """Calculate the number_of_minutes."""
    number_of_minutes = number_of_layers * 2
    return number_of_minutes 
print(preparation_time_in_minutes(2))

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the elapsed_time_in_minutes."""    
    elapsed_time_in_minutes = elapsed_bake_time + preparation_time_in_minutes(number_of_layers)
    return elapsed_time_in_minutes
print(elapsed_time_in_minutes(3, 20))

