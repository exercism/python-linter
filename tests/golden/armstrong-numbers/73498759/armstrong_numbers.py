def is_armstrong_number(number):
    if number < 10:
        return True
    copy, num = [], number
    while number > 0:
        copy.append(number % 10)
        number = number // 10
    l = len(copy)
    print(l)
    print(list(map(lambda n: n ** l, copy)))
    return num == sum(list(map(lambda n: n ** l, copy)))
