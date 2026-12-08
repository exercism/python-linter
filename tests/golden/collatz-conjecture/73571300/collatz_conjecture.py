def steps(number):
    steps_count = 0
    reached_one = False

    if number < 1:
        raise ValueError("Only positive integers are allowed")

    elif number == 1:
        return steps_count

    else:
        while not reached_one:
            steps_count += 1
            if number % 2 == 0:
                number = number / 2
            else:
                number = (number * 3) + 1
    
            if number == 1:
                reached_one = True

    return steps_count
