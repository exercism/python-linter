def is_armstrong_number(number):

    str_number = str(number)

    total = 0
    
    str_number[0]

    for i in str_number:
    
        int_number = int(i)
    
        total += (int_number**(len(str_number)))
    
    if total == number:
        return True
    else:
        return False
