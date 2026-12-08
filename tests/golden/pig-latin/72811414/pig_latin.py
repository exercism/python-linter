def translate_word(text): 

    vowels = ["a", "e", "i", "o", "u"]

    if text.startswith(tuple(vowels)) or text.startswith("xr") or text.startswith("yt"):
        return text + "ay"

    for i, char in enumerate(text):
        if char == "y" and i > 0:
            break
        
        if char in vowels and not (i > 0 and text[i - 1] == "q" and char == "u"): 
            break

    return text[i:] + text[:i] + "ay"


def translate(text):
    words = text.split()

    translated_words = []

    for word in words: 
        translated_words.append(translate_word(word))
        
    return " ".join(translated_words)

    
    
    
