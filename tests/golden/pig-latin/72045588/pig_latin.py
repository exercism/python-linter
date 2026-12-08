def find_pos_of_vowels(text): 
    retPos = -1
    a = text.find("a")
    retPos = len(text)+1
    text.find("e")
    if (a < retPos and a != -1) : 
        retPos = a

    e = text.find("e")
    if (e < retPos and e != -1) : 
        retPos = e
    
    i = text.find("i")
    if (i < retPos and i != -1) :
        retPos = i
    
    o = text.find("o")
    if (o < retPos and o != -1) :
        retPos = o
    
    u = text.find("u")
    if (u < retPos and u != -1) :
        retPos = u

    if (retPos == len(text)+1) :
        retPos = -1
    
    return retPos

def translate_word(text) :
    pos_of_vowels = find_pos_of_vowels(text)
    if (pos_of_vowels == 0):
        return text + "ay"
     #   return text[1:] + text[0] + "ay"
    
    if (text.startswith("xr") or text.startswith("yt")): 
        return text + "ay"

    
    pos_of_qu = text.find("qu")
    pos_of_y = text.find("y")
    if (pos_of_y != -1 and (pos_of_vowels ==-1 or pos_of_y < pos_of_vowels) and (pos_of_qu == -1 or pos_of_y < pos_of_qu)) :
        start = ""
        end = ""
        if (pos_of_y == 0) :
            start = text[:pos_of_y+1]
            end = text[pos_of_y+1:]
        else :
            start = text[:pos_of_y]
            end = text[pos_of_y:]
        return end + start + "ay"
    
    if (pos_of_qu != -1 and (pos_of_qu < pos_of_vowels or pos_of_vowels == -1)) :
        start = text[:pos_of_qu+2]
        end = text[pos_of_qu+2:]
        return end + start + "ay"
    
    if find_pos_of_vowels != -1 : 
        start = text[:pos_of_vowels]
        end = text[pos_of_vowels:]
        return end + start +"ay"

    return text


def translate(text):
    text_list = text.rsplit(" ")
    return_text = ""
    for word in text_list:
        if (len(return_text) > 0 ) :
            return_text = return_text + " "
        return_text = return_text + translate_word(word)

    return return_text
        
    
