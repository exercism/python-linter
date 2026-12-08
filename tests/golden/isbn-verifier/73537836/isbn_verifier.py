"""ISBN check"""
def is_valid(isbn):
    """ISBN check"""
    isbn_simple = isbn.replace("-","")
    valid_pos = True

    if len(isbn_simple) != 10:
        return False
        
    #Check is all the right positions are digits
    for item in range(10):
        if not (isbn_simple[item].isdigit() or (item == 9 and isbn_simple[9] == "X")):
            valid_pos = False
            return False
            break

    if isbn_simple[9] == "X" and valid_pos:
        isbn9 = 10
    else:
        if isbn_simple[9].isdigit():
            isbn9 = int(isbn_simple[9]) 
        
    
    

    if valid_pos:     
        return  (int(isbn_simple[0]) *10 + int(isbn_simple[1])*9 + int(isbn_simple[2])*8 + int(isbn_simple[3])*7 +\
                 int(isbn_simple[4])*6 + int(isbn_simple[5])*5 + int(isbn_simple[6])*4 + int(isbn_simple[7])*3 +\
                 int(isbn_simple[8])*2 + isbn9*1) % 11 == 0
        
            
    return False
