def is_valid(isbn):
    
    if not isbn:
        return False
        
    new_isbn = isbn.split("-")
    new_isbn_word = "".join(new_isbn)

    if len(new_isbn_word) != 10:
        return False

    if not new_isbn_word[-1].isdigit() and new_isbn_word[-1] != "X":
        return False
        
    if not new_isbn_word[:-1].isdigit():
        return False

    

    if new_isbn_word[-1] == "X":
        isbn_int = new_isbn_word.split("X")[0]
        modFind =  ((int(isbn_int[0]) * 10) + (int(isbn_int[1]) * 9) + (int(isbn_int[2]) * 8) + (int(isbn_int[3]) * 7) + (int(isbn_int[4]) * 6) + (int(isbn_int[5]) * 5) + (int(isbn_int[6]) * 4) + (int(isbn_int[7]) * 3) + (int(isbn_int[8]) * 2) + (10 * 1)) % 11
        if modFind == 0:
            return True
        return False
        
    elif new_isbn_word[-1] != "X":
        isbn_int = new_isbn_word
        modFind =  ((int(isbn_int[0]) * 10) + (int(isbn_int[1]) * 9) + (int(isbn_int[2]) * 8) + (int(isbn_int[3]) * 7) + (int(isbn_int[4]) * 6) + (int(isbn_int[5]) * 5) + (int(isbn_int[6]) * 4) + (int(isbn_int[7]) * 3) + (int(isbn_int[8]) * 2) + (int(isbn_int[9]) * 1)) % 11
        if modFind == 0:
            return True
        return False
    

    
        
            
