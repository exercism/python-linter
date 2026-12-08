def steps(number):
    if number<1: raise ValueError("Only positive integers are allowed")
    flag = number
    steps = 0
    while flag != 1:
        if flag%2==0:    flag/=2
        else:    flag = (flag*3)+1
        steps+=1
    return steps
