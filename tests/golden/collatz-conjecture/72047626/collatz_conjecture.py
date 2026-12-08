def steps(number):
    step=0
    if isinstance(number,int) and number>0:
        while True:
            if number==1:
                break
            if number%2==0:
                number=number/2
                step+=1
            else:
                number=number*3+1
                step+=1
        return step
    else:
        raise ValueError("Only positive integers are allowed")
