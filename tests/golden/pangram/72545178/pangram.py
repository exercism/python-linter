letters={'a':False, 'b':False, 'c':False, 'd':False, 'e':False, 'f':False, 'g':False, 'h':False, 'i':False, 'j':False, 'k':False, 'l':False, 'm':False, 'n':False, 'o':False, 'p':False, 'q':False, 'r':False, 's':False, 't':False, 'u':False, 'v':False, 'w':False, 'x':False, 'y':False, 'z':False}

def is_pangram(sentence):
    txt = sentence.lower()
    procesable = list(txt)

    for char in procesable:
        letter_is = letters.get(char)
        if letter_is == False:
            letters.update({char : True})
			
    full = full_dict()
    clean_letters()
    return full

def full_dict():
    for letter in letters:
        letter_is = letters.get(letter)
        if letter_is == False:
            return False
    return True

def clean_letters():
    for letter in letters:
        letters.update({letter : False})
    return


