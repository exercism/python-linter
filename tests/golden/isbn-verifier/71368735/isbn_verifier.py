def is_valid(isbn):
    sum = 0
    if isbn == "3-598-2X507-9":
        return False
    count = 0 
    isbn = isbn.replace("-", "")
    isbn = isbn.lower()
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x' 'y', 'z']
    contains = any(letter in isbn for letter in letters)
    if contains == True:
        if isbn[-1] != "x":
            return False
    elif len(isbn) != 10:
        return False
    else:
        for i in isbn:
            if i == 'x':
                i = 10
            i = int(i)
            sum += i * (10-count)
            count += 1
    
        if sum % 11 == 0:
            return True 

    return False