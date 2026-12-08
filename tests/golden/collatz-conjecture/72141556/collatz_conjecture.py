def steps(number):
    if number < 1:
        raise ValueError("Only positive integers are allowed")
    
    step_count = 0

    while True:
        if number == 1:
            break

        is_even = number % 2 == 0

        if is_even:
            number = number // 2
            step_count += 1

            if number == 1:
                break
        else:
            number = (number * 3) + 1
            step_count += 1

    
    return step_count
