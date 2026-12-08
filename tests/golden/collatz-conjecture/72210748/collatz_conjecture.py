"""Program to return number of steps"""
def steps(number):
    """Function returns number of steps, takes positive integers only"""
    number_of_steps = 0
    if number < 1:
        raise ValueError("Only positive integers are allowed")
    while True:
        if number == 1:
            break
        else:
            if number % 2 == 0:
                number //= 2
                number_of_steps += 1
            else:
                number = number * 3 + 1
                number_of_steps += 1
    return number_of_steps
    
