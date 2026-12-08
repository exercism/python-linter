def is_armstrong_number(number):
    b = str(number)
    a= len(b)
    l = 0
    if number >= 0 and number <=9:
        return number == number
    if a == 2:
        return number == l
    for i in b:  
        l += int(i) ** a
    
    
    return l == number
