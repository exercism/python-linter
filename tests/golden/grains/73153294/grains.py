def square(number):
    
    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")

    grain = 0
    for number in range(number):
        if number == 0:
            grain = 1
        else:
            grain *= 2

    return grain

def total():
    total = 0
    for i in range(1,65):
        total += square(i)
    return total
