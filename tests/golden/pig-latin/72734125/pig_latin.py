def translate(text):
    vowels = ("a", "e", "i", "o", "u")
    consonants = ("b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "p", "q", "r", "s", "t", "v", "w", "x", "y", "z")
    ay = "ay"
    translated_words = []
    words = text.split()

    for word in words:

        if word.startswith(vowels + ("xr", "yt")):
            translated_word = word + ay + " "
            translated_words.append(translated_word)
        
        elif word.find("qu") != -1 and word.find("qu") <= 1:
            if word.find("qu")  == 0:
                translated_word = word[2:] + "qu" + ay + " "
                translated_words.append(translated_word)
            elif word.find("qu") >= 1:
                index = word.find("qu") + 2
                translated_word = word[index:] + word[:index] + ay + " "
                translated_words.append(translated_word)

        elif word.find("y") != -1 and word.find("y") <= 2 and word.find("y") != 0:
                    
            if word.find("y") >= 1:
                index = word.find("y")
                translated_word = word[index:] + word[:index] + ay + " "
                translated_words.append(translated_word)

        elif word.startswith(consonants):
            text_list = list(word)
            index = 0
            index1 = 0
            while index1 < len(word) and text_list[0] in consonants:
                text_list.append(text_list[index])
                text_list.remove(text_list[index])
                index1 += 1
            new_2 = ""
            for texter in text_list:
                new_2 += texter
            translated_word = new_2 + ay + " "
            translated_words.append(translated_word)

    string = ""
    for translated in translated_words:
        string += translated

    return string.strip()



print(translate("quick abel rhythm krach mmmmm"))
