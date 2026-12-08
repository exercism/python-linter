def square(number):
    if number<1:
        raise ValueError("square must be between 1 and 64")
    elif number>64:
        raise ValueError("square must be between 1 and 64")
    else:
        return 2 ** (number-1)
        
    pass


def total():

    return (2 ** 64)-1 
    
    pass
