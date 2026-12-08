def square(number):
    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")
    total = 1   
    
    for i in range(number) : 
        if i == 0 :
            total = total
        
        else :
            total = total*2

    return total

def total():
    somme = 0 
    for i in range(1,65):
        somme = somme + square(i)
    return somme
    
