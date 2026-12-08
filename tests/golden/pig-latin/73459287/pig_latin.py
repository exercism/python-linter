def is_vowel(character):
    if character == "a" or character == "e" or character == "i" or character == "o" or character == "u":
        return True 
    return False

def is_there_vowel(text):
    for c in text:
        if is_vowel(c):
            return True
    return False

def apply_consonants(text):
    consonants = ""
    for c in text: 
        if is_vowel(c):
            break 
        consonants += c 
    new_word = text[len(consonants):]
    new_word += consonants
    return new_word 

def apply_qu(text):
    consonants = ""
    for c in text:
        if is_vowel(c) and c != "u":
            break
        consonants += c 
    new_word = text[len(consonants):]
    new_word += consonants
    return new_word

def apply_y(text):
    consonants = ""
    for c in text: 
        if c == "y":
            break
        consonants += c
    new_word = text[len(consonants):]
    new_word += consonants
    return new_word

def work_with_sentence(sentence_list): 
    sentence = ""
    for word in sentence_list:
        if is_vowel(word[0]) or word[:2] == "xr" or word[:2] == "yt":
            sentence += word + "ay"
        elif not is_vowel(word[0]) and "qu" not in word and "y" not in word:
             sentence += apply_consonants(word) + "ay"
        elif not is_vowel(word[0]) and "qu" in word and "y" not in word:
            sentence += apply_qu(word) + "ay"
        elif not is_vowel(word[0]) and "qu" not in word and "y" in word and not is_there_vowel(word):
            sentence += apply_y(word) + "ay"
        else: 
            sentence = apply_consonants(word) + "ay"
        sentence += " "
    return sentence 


def translate(text):
    translated_text = ""
    if " " in text: 
        sentence = list()
        new_word = ""
        length = ""
        for c in text:
            length += c
            if c == " ":
                sentence.append(new_word)
                new_word = ""
                continue
            new_word += c
            if len(length) == len(text):
                sentence.append(new_word)
                new_word = "" 
        translated_text = work_with_sentence(sentence)
        return translated_text[0:len(translated_text) - 1]
    if is_vowel(text[0]) or text[:2] == "xr" or text[:2] == "yt":
        translated_text = text + "ay"
    elif not is_vowel(text[0]) and "qu" not in text and "y" not in text:
        translated_text = apply_consonants(text) + "ay"
    elif not is_vowel(text[0]) and "qu" in text and "y" not in text:
        translated_text = apply_qu(text) + "ay"
    elif not is_vowel(text[0]) and "qu" not in text and "y" in text and not is_there_vowel(text):
        translated_text = apply_y(text) + "ay"
    else: 
        translated_text = apply_consonants(text) + "ay"
    return translated_text 