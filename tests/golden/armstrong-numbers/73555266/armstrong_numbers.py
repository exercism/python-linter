def power(num, n):
    return num ** n

def is_armstrong_number(number):
    sum = 0
    numbers = list()
    origin_number = number
    while number > 0:
        numbers.append(number % 10)
        number = number // 10

    for i in numbers:
        sum = sum + power(i, len(numbers))

    return origin_number == sum
    
        
