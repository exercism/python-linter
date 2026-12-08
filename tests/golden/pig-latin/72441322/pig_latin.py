def translate(text):
    if " " in text:
        indiv_words = text.split()
        piglatin_words = []
        for word in indiv_words:
            piglatin_words.append(translate(word))
        return " ".join(piglatin_words)
    vowels = ["a", "e", "i", "o", "u"]
    if rule1(text):
        return text + "ay"
    elif rule3(text):
        moving_part_idx = text.find("qu")
        return text[moving_part_idx + 2:] + text[:moving_part_idx+2] + "ay"
    elif rule4(text):
        moving_part_idx = text.find("y")
        return text[moving_part_idx:] + text[:moving_part_idx] + "ay"
    else:
        vowel_index = first_vowel(text)
        return text[vowel_index:] + text[:vowel_index] + "ay"


def rule1(text):
    first_letter = text[0]
    first_two_letters = text[0:2]
    vowels = ["a", "e", "i", "o", "u"]
    phrases = ["xr", "yt"]
    return first_letter in vowels or first_two_letters in phrases

def rule3(text):
    key_text = "qu"
    key_text_index = text.find(key_text)
    vowels = ["a", "e", "i", "o", "u"]
    if key_text_index == -1 or first_vowel(text[:key_text_index]) >= 0:
        return False
    return True

def rule4(text):
    y_index = text.find("y")
    vowels = ["a", "e", "i", "o", "u"]
    if y_index <= 0 or first_vowel(text[:y_index]) >= 0:
        return False
    return True

def first_vowel(text):
    vowels = ["a", "e", "i", "o", "u"]
    first_idx = len(text)
    for letter in text:
        if letter in vowels:
            letter_idx = text.find(letter)
            if letter_idx < first_idx:
                first_idx = letter_idx
    if first_idx != len(text):
        return first_idx
    return -1