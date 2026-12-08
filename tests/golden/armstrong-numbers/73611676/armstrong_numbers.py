def is_armstrong_number(number):
    d = len(str(number))
    total = 0
    for n in str(number):
        total += int(n)**d
    return total == number or number == 0
