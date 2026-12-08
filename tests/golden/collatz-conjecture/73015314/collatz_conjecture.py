def steps1(number, count=0):
    if number<=0:
        raise ValueError("Only positive integers are allowed")
    if number>1:
        count+=1
        if number%2==0:
            return steps(number//2, count)
        return steps(number*3+1, count)
    return count
    
    
def steps(number):
    count=0
    if number<=0:
        raise ValueError("Only positive integers are allowed")
    while number>1:
        count+=1
        if number%2==0:
            number = number//2
        else:
            number = number*3+1
    return count