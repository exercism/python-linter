import re
def is_valid(isbn):
    cleaned = isbn.replace("-", "")
    list_isbn = list(cleaned)
    length = len(list_isbn)
    #length check
    if length != 10:
        return False
    temp = 0
    total = 0
    for i in range(9):
        if list_isbn[i].isalpha() == True:
                     return False
    if list_isbn[9].isdigit() == True or list_isbn[9] == "X":
        for i in range(10):
            if list_isbn[9] == "X":
                list_isbn[9] = '10'
            temp = int(list_isbn[i]) * (10-i)
            total = total + temp
        if total % 11 == 0:
            return True
        return False
    return False