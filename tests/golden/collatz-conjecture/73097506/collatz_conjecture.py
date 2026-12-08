def steps(number):
    if number <= 0:
        raise ValueError("Only positive integers are allowed")
    cnt_step = 0
    while True:
        if number == 1:
            break
        if number % 2 == 0:
            number = number // 2
        else:
            number = number * 3 + 1
        cnt_step += 1
    return cnt_step
