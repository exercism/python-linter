#This function will conduct the necessary steps
def steps(number):
    if number <= 0:
        raise ValueError('Only positive integers are allowed')
    
    value = number #Sets value to be formulated
    steps_taken = 0 #Given steps taken

    while True:
        if value == 1:
            break

        if value % 2 == 0:
            steps_taken += 1
            value = value / 2
        elif value % 2 != 0:
            steps_taken += 1
            value = (3 * value) + 1

    return steps_taken