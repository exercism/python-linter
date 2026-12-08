def steps(number):
    step=0
    value=number
    if number<=0 or not isinstance(number, int):
        raise ValueError("Only positive integers are allowed")
    while True:
        if value==1:
            return step
            break
        else:
            if value%2==0:
                value=value/2
                step+=1
            else:
                value=value*3 +1
                step+=1
        
