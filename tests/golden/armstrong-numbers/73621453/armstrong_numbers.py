def is_armstrong_number(number):
    number_of_digits = len(str(abs(number)))
    total = 0
    for digit in str(number):
        total += int(digit)**number_of_digits

    if number == total:
        return True
    else:
        return False
        