def rotate(text,key):
    d_klein = {}
    d_klein = {}
    d_groß = {}
    Alphabet_klein = "zabcdefghijklmnopqrstuvwxy"
    string = ""
    
    for i in range(26):
            d_klein[i] = Alphabet_klein[i]
            d_groß[i] = Alphabet_klein[i].upper()

    for i in text:
        if i in Alphabet_klein or i in Alphabet_klein.upper():
            for k1,value1 in d_klein.items():
                if i == value1:
                    string += d_klein[(k1+key)%26]
            
            for k2, value2 in d_groß.items():
                if i == value2:
                    string += d_groß[(k2+key)%26]
        else:
            string += i
    return string