def is_armstrong_number(number):
    total = 0
    NumString = str(number)
    NumStringLength = len(NumString)

    while number > 0:
        digit = number % 10
        total += digit ** NumStringLength
        number //= 10
    return total == int(NumString)
