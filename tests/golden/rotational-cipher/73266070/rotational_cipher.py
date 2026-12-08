def rotate(text, key):
    zeichen = len(text)
    zähler = 0
    liste = list(text)
    while zähler < zeichen:
        buchstabe = text[zähler]
        position = ord(buchstabe)

        a = position >= 97
        b = position <= 122
        c = position >= 65
        d = position <= 90
        if a and b:
            shift = position + key
            if shift > 122:
                shift -= 26
            liste[zähler] = chr(shift)
    
        elif c and d:
            shift = position + key
            if shift > 90:
                shift -= 26
            liste[zähler] = chr(shift)
            
        else:
            liste[zähler] = chr(position)
        zähler += 1
    text_1 = ''.join(liste)
    return text_1