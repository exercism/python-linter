def is_armstrong_number(number):
    length = len(str(abs(number)))

    digits = []
    for i in range(length):
        digit = (number//(10**i)) % 10
        digits.append(digit)

    sum = 0
    for digit in digits:
        sum += digit ** length

    return number == sum
        
        
