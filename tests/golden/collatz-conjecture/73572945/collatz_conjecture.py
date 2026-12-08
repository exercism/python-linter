def steps(number):
    iter = 0
    if number <= 0:
        raise ValueError("Only positive integers are allowed")
    elif number ==1:
        return iter
    
    elif number%2 ==1:
        number = number*3+1
        
        return steps(number)+1

    elif number%2 ==0:
        number = number/2
        
        return steps(number)+1

