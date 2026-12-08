def steps(number):
    try:
        isinstance(number, int) 
    except: 
        ValueError("only positive integers are allowed")
    if number<=0:
        raise ValueError("Only positive integers are allowed")
    counter=0
    while number != 1:
        counter +=1
        if number % 2==0:
            number=number/2
        else:
            number=number*3+1
    return counter
        
        
        
