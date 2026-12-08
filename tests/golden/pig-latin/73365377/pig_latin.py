def translate_word(text):
    vowels = "aeiou"

    if text[0] in vowels or text[:2] == "xr" or text[:2] == "yt":
        return text + "ay"

    consonants = ""

    for i in range(len(text)):
        if text[i:i+2] == "qu":
            consonants = consonants + "qu"
            break

        elif text[i] in vowels:
            break

        elif text[i] == "y" and i > 0:
            break

        else:
            consonants = consonants + text[i]

    return text[len(consonants):] + consonants + "ay"


def translate(text):
    translated_words = []

    for word in text.split():
        translated_words.append(translate_word(word))

    return " ".join(translated_words)