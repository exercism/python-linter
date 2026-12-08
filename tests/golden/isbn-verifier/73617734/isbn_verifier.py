def is_valid(isbn):
    if len(isbn.replace('-',''))!=10:
        return False
    sum = 0
    for index,number in enumerate(isbn.replace('-','')):
        if number not in '1234567890':
            if index!=9 or index==9 and number!='X':
                return False
            number="10"
        sum += int(number)*(10-index)
    if sum%11!=0:
        return False
    return True
    pass
