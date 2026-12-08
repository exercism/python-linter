def steps(number):

    steps_counts = 0
    if number <= 0 :
        raise ValueError("Only positive integers are allowed")
    else:
        while True :
            if number == 1:
                break
            if number % 2 == 0 :
                number = number // 2
                steps_counts += 1
                continue
            if number % 2 != 0:
                number = number * 3 + 1
                steps_counts += 1
                continue

        print(steps_counts)
    return steps_counts