def is_valid(isbn):
    '''
    multiplier = [i for i in range(10,0,-1)]
    cleaned_isbn = [i for i in isbn if i != '-']
    total = 0
    if len(cleaned_isbn) != 10:
        return False
    for x, y in zip(cleaned_isbn, multiplier):
        total += x*y
    '''
    cleaned_isbn = isbn.replace('-','')
    valid = 0
    
    value = 0 
    i=0
    if len(cleaned_isbn) != 10:
        return False
    if cleaned_isbn[-1] not in '0123456789X':
        return False
    try:
        valid = int(cleaned_isbn[:-1])
    except:
        return False
        
    
    for char in cleaned_isbn[:-1]:
        value+= int(char)*(10-i)
        i+=1

    if cleaned_isbn[-1] == 'X':
        value += 10
    else:
        value += int(cleaned_isbn[-1])

    return value%11 == 0