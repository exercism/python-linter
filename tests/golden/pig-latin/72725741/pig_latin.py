def translate(text):
    vowels = ("a", "e", "i", "o", "u")
    consonants = ("b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "p", "q", "r", "s", "t", "v", "w", "x", "y", "z")
    ay = "ay"

    if text.startswith(vowels + ("xr", "yt")):
        new_1 = text + ay
        return new_1

    elif text.find("qu") != -1 and text.find("qu") <= 1:

        if text.find("qu")  == 0:
            text = text[2:] + "qu" + ay
            return text
        elif text.find("qu") >= 1:
            index = text.find("qu") + 2
            text = text[index:] + text[:index] + ay
            return text

    elif text.find("y") != -1 and text.find("y") <= 2 and text.find("y") != 0:
            
            if text.find("y") >= 1:
                index = text.find("y")
                text = text[index:] + text[:index] + ay
                return text
    
    elif text.startswith(consonants):
        text_list = list(text)
        index = 0
        index1 = 0
        while index1 < len(text) and text_list[0] in consonants:
            text_list.append(text_list[index])
            text_list.remove(text_list[index])
            index1 += 1
        new_2 = ""
        for texter in text_list:
            new_2 += texter
        return new_2 + ay
    
    
        
            

print(translate("rhythm"))
