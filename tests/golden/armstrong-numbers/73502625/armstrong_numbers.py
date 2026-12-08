def is_armstrong_number(number):
    n = number
    str_number = str(number)
    length = len(str_number)
    digits = [int(digit) for digit in str_number]
    result = 0
    for number in digits:
        result += number**length
    if result == n:
        return True
    else:
        return False