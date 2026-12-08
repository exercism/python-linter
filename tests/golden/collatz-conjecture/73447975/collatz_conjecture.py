"""write a function to test the Collatz Conjecture"""

def steps(number):
    """return the number of steps taken to reach 1 according to the rules of 
    the Collatz Conjecture"""
    
    if number < 1 or type(number) != int:
        raise ValueError("Only positive integers are allowed")

    step_number = 0
    while True:
        
        if number == 1:
            break
        elif number % 2 == 0:
            number = number / 2
        elif number % 2 == 1:
            number = number * 3 + 1 

        step_number += 1
    
    return step_number
