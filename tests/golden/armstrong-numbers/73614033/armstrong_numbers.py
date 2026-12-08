def is_armstrong_number(number):
    len = 0
    num = number
    if num == 0:
        len = 1
        
    while num > 0:
        num //= 10
        len += 1
    
    digits = []
    for i in range(len + 1):
        digit = (number // (10**i)) % 10
        digits.append(digit)
    
    sum = 0
    for digit in digits:
        sum += digit ** len

    return number == sum
        
