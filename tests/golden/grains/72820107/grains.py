
grains = []
total_grains = 0
def initialize_array():
    global grains
    global total_grains
    grain_count = 0
    for i in range(64):
        if i == 0:
            grain_count = 1;
            grains.append(grain_count)
        elif i == 1:
            grain_count = 2
            grains.append(grain_count)
        else:
            grain_count = grain_count*2
            grains.append(grain_count)
        total_grains += grain_count
initialize_array() # Runs automatically on import


def square(number):
    global total_grains
    if number <=0 or number > 64:
        raise ValueError("square must be between 1 and 64")
    return grains[number-1]


def total():
    global total_grains
    return total_grains
