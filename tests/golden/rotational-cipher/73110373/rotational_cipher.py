def rotate(text, key):
    plain = "abcdefghijklmnopqrstuvwxyz"
    if 0 < key < 26:
        cipher = plain[key:] + plain[:key]
    elif key == 26 or key == 0:
        cipher = plain
    new = ""
    for letter in text:
        if letter.isalpha():
            index = plain.index(letter.lower())
            if letter.islower():
                new += cipher[index]
            elif letter.isupper():
                new += cipher[index].upper()
        else:
            new += letter
    return new
            
        
