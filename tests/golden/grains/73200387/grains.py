


TOT = 64
SQ = 0



def square(number):
    if number <= 64 and number >= 1:
        exponent = number - 1
        SQ = pow(2,exponent)
    elif number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")
    return SQ



def total():
    COUNT = 1
    SUM = 0
    while COUNT <= 64:
        SUM = SUM + pow(2,COUNT-1)
        COUNT = COUNT + 1
        continue 
    return SUM

    
