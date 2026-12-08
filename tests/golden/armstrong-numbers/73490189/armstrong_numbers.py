def is_armstrong_number(number):
    if (number == 0):
        return True
    digit_list = list()
    make_list_into_digits(number, digit_list)
    number_digits = len(digit_list)
    acc = 0
    for digit in digit_list:
        acc += pow(digit, number_digits)
    return acc == number
    
def make_list_into_digits(number, list):
    inner_num = number
    while inner_num > 9:
        list.append(inner_num % 10)
        inner_num = inner_num // 10
    list.append(inner_num)
    pass