def raise_bounds_error():
    raise ValueError("square must be between 1 and 64")

def square(number):
    # If the boundary check is False, the 'or' forces the error function to run
    (1 <= number <= 64) or raise_bounds_error()
    
    return 1 << (number - 1)

def total():
    return (1 << 64) - 1
