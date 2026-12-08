def translate(text):
    vowels = ("a", "e", "i", "o", "u")
    consonants = ("b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "p", "q", "r", "s", "t", "v", "w", "x", "y", "z")
    ay = "ay"

    if text.startswith(vowels + ("xr", "yt")):
        new_1 = text + ay
        return new_1

    elif text.find("qu") != -1 and text.find("qu") <= 1:
        text_list = list(text)

        if text.find("qu")  == 0:
            text = text[2:] + "qu" + ay
            return text
        elif text.find("qu") >= 1:
            index = text.find("qu") + 2
            text = text[index:] + text[:index] + ay
            return text

    elif text.find("y") != -1 and text.find("y") <= 1 and text.find("y") != 0:
            text_list = list(text)
    
            if text.find("y") >= 1:
                index = text.find("y")
                text = text[index:] + text[:index] + ay
                return text
    
    elif text.startswith(consonants):
        text_list = list(text)
        index = 0
        while text_list[index] in consonants:
            text_list.append(text_list[index])
            text_list.remove(text_list[index])
        new_2 = ""
        for texter in text_list:
            new_2 += texter
        return new_2 + ay
    
    
        
            

print(translate("quick fast run"))
