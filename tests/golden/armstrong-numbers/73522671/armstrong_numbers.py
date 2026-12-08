import sys
import math

def is_armstrong_number(number):
    num = number
    digits = []
    while num != 0:
        digits.append(num % 10)
        num = num // 10

    add = 0
    if digits != []:
        add = sum([x ** len(digits) for x in digits])
    
    return number == add
