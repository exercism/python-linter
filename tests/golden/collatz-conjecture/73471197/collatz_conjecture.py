def steps(number):
    """
    This function takes one input, and returns the number of takes it took to fulfil the Collatz Conjecture.

    parametrs: 
        number: can be anything, but only accepted if it is int and greater than 0
    return (int) : returns the number of steps it took to reach 1. 

    Here, I used two if conditions to check if the number is positive integer, and if number is equal to 1. The number is then saved to a list, if positive, and then     the maths operation is done. Each iteration is saved to the list and then once it reaches 1, we take the count of list, and substract one from it ( started the       list from the original number). 

    The other way is to just use a incrementing variable, it saves memory and faster. It is for second iteration
    """
    if type(number) != int or number <= 0:
        raise ValueError("Only positive integers are allowed")
    elif number == 1:
        return 0
    else: 
        count = []
        count.append(number)
        number_to_check = count[-1]
        while number_to_check != 1:
            if number_to_check % 2 == 0:
                number_to_check = int(number_to_check / 2)
            else: number_to_check = (number_to_check * 3) + 1
            count.append(number_to_check)
            value = (len(count)) - 1
        return value
        

    
