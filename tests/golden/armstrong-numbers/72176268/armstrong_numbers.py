def is_armstrong_number(number):
    """Checks if a number is an Armstrong number.
    
    Parameters:
        number(int): positive integer
    
    Returns:
        bool: flag that states if the Armstrong check is surpassed
    
    Function that checks if a number has the Armstrong property returning a boolean value.
    """
    
    #Input check
    if number < 0:
        raise ValueError("number must be a positive integer.")

    figure_index = 1
    meter = 10
    while True:
        if number < meter:
            break
        figure_index += 1
        meter = meter*10

    sum = 0
    change = number
    meter = meter/10
    while True:
        sum += (change//meter)**figure_index
        change = change % meter
        meter = meter/10
        if meter < 1:
            break

    return sum == number
        

    