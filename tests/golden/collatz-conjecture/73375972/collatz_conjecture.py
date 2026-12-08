def steps(number):
    steps = 0
    if number <= 0:
        raise ValueError("Only positive integers are allowed")
    auxNumber = number
    while True:
        if auxNumber == 1:
            break
        if auxNumber % 2 == 0:
            auxNumber = auxNumber/2
            steps += 1
        else:
            auxNumber = auxNumber * 3 + 1
            steps += 1

    return steps
