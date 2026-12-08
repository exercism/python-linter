def steps(number):
    if number<=0:
        raise ValueError("Only positive integers are allowed")
    step = 0
    while True:
        if number == 1:
            break
        if number%2==0:
            number = number / 2
        else:
            number = number * 3 + 1
        step = step + 1

    return step