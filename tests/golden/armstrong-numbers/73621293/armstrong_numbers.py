def is_armstrong_number(number):
    total = 0
    numString = str(number)
    numStringLength = len(numString)

    while number > 0:
        digit = number % 10
        total += digit ** numStringLength
        number //= 10
    return total == int(numString)
