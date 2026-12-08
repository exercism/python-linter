from turtle import st


def steps(number):
    if number<1:
        raise ValueError("Only positive integers are allowed")
    num_of_steps=0
    while(number!=1):
        num_of_steps+=1
        if(number%2==0):
            number=number//2
        else:
            number=number*3+1
        
    return num_of_steps

print(steps(12))