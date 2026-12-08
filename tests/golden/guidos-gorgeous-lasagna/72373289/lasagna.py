EXPECTED_BAKE_TIME = 40
def bake_time_remaining(le_nombre_de_minutespassées): 
    """lcc,cf
    """
    return EXPECTED_BAKE_TIME -  le_nombre_de_minutespassées
def preparation_time_in_minutes(number_of_layers):
    """also here
    """
    return number_of_layers * 2
def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """and finally here
    """
    return (number_of_layers * 2) + elapsed_bake_time