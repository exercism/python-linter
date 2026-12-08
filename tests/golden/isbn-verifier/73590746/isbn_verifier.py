def is_valid(isbn):
    '''
        isbn = isbn.replace('-', '')
    for character in isbn[:-1]:
        if not character.isdigit():
            return False
    processed = isbn[:-1]
    if len(processed) == 9:
        if isbn[-1] == 'X':
            check = 10
        elif isbn[-1].isdigit():
            check = int(isbn[-1])
        else:
            return False
        new = [int(digit) * (10 - idx) for idx, digit in enumerate(processed)]
        return (sum(new) + check) % 11 == 0
    return False
    '''

    isbn = list(isbn.replace('-', ''))
    if len(isbn) != 10: return False
    if isbn[-1] == 'X': isbn[-1] = '10'    
    if not all([char.isdigit() for char in isbn]): return False
    return sum(int(x) * y for x,y in zip(isbn, range(10, 0, -1)))%11 == 0