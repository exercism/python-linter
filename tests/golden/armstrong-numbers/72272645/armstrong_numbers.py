import math

def is_armstrong_number(number):
    total = 0
    num = number
    num_length = len(str(num))

    while True:
        if num == 0:
            break
        
        total += int(math.pow(num % 10, num_length))
        num //= 10


    return total == number