def is_armstrong_number(number):

    number_str = str(number)
    number_length = len(number_str)
    number_list = list(number_str)
    sum_of_number = 0

    for armstrong in number_list:
        sum_of_number += (int(armstrong) ** number_length)

    if sum == number:
        return True
    return False

print(is_armstrong_number(154))