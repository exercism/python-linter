def steps(number):
    if number%1>0 or number<=0:
        raise ValueError("Only positive integers are allowed")
    nr_steps = 0
    while True:
        if number == 1:
            break
        elif number%2 == 0:
            number = number/2
        else:
            number = number*3+1
        nr_steps += 1
    return nr_steps
    
