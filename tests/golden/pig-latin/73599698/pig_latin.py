def translate(text):
    translated_words = []
    for word in text.split():
        vowels = ("a", "e", "i", "o", "u", "A", "E", "I", "O", "U")
        if word.startswith(("xr", "yt")) or word.startswith(vowels):
            translated_words.append(word + "ay")
            continue
        for index, char in enumerate(word):
            if char in vowels or char.lower() == "y" and index > 0:
                if char.lower() == "u" and index > 0 and word[index - 1].lower() == "q":
                    index = index + 1
                
                break
        translated_words.append(word[index:] + word[:index] + "ay")

    return " ".join(translated_words)
            