def is_armstrong_number(number):
    sum = 0;
    numString = str(number)
    numStringLength = len(numString)

    while number > 0:
        digit = number % 10
        sum += digit ** numStringLength
        number //= 10
    return sum == int(numString)
