def steps(number):
    if number < 1:
        raise ValueError("Only positive integers are allowed")
    else:
        total_steps = 0
        while True:
            if number == 1:
                break
            else:
                if number % 2 == 0:
                    number = number // 2
                else:
                    number = number * 3 + 1
            total_steps = total_steps + 1

    return total_steps