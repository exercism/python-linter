

def steps(number):
    x=0
    if number == 1:
        return x
    elif number>0:
        while number>1:
            print(number, "шаг: ", x)
            x+=1
            if number%2 ==0:
                number = number//2
                continue
            else:
                number = number*3+1
        else:
            return x 
    else:
        raise ValueError("Only positive integers are allowed")
