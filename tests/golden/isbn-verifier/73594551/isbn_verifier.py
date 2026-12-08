import re

def is_valid(isbn):
    """clean up all the connectors first, then iterate through the parts and test the formula"""
    #if the original number is continuous, then we also need to split them into single digits
    parts = [item for item in re.split(r"[\s-]+", isbn) if item]
    clean_isbn = []
    for item in parts:
        temp = list(item)
        clean_isbn.extend(temp)

    check_list = list('1234567890xX')
    
    total, weight = 0, len(clean_isbn)

    if weight != 10:
        return False
    
    for item in clean_isbn:
        if item in check_list:
            if (item == 'X' or item == 'x') and weight == 1:
                digit_item = 10
            elif item not in ['X','x']:
                digit_item = int(item)
            else: 
                return False
        else:
            return False
        total = total + weight * digit_item
        weight = weight - 1

    result = total % 11
    return True if result == 0 else False
