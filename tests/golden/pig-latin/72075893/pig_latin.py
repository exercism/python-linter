""" Module that can translate normal words to pig latin
"""

def find_first_vowel(word):
    """ Function that returns the index of first vowel in a word
    """
    vowels = "aeiou"
    
    for index, char in enumerate(word):
        if char in vowels:
            return index
    else:
        return -1

def translate_word(word):
    """ Function to translate a given word to piglatin
    """
    translation = ""
    lower_case_word = str(word).lower()
    if lower_case_word[0] in "aeiou":
        translation = lower_case_word + "ay"
    elif lower_case_word.startswith("xr") or lower_case_word.startswith("yt"):
        translation = lower_case_word + "ay"
    else:  # stats with consonant and not xr ot yt
        qu_index = lower_case_word.find("qu")
        y_index = lower_case_word.find("y")
        vowel_index = find_first_vowel(lower_case_word)
        if y_index == -1 and qu_index == -1:
            translation = (
                lower_case_word[vowel_index:] + lower_case_word[:vowel_index] + "ay"
            )
        if qu_index != -1 and vowel_index > qu_index:
            translation = (
                lower_case_word[qu_index + 2 :] + lower_case_word[: qu_index + 2] + "ay"
            )
            return translation
        if y_index != -1 and vowel_index != -1:
            if y_index < vowel_index:
                translation = (
                    lower_case_word[y_index + 1 :]
                    + lower_case_word[: y_index + 1]
                    + "ay"
                )
                print(f"{lower_case_word} with y translated to: {translation}")
            else:
                translation = (
                    lower_case_word[vowel_index:] + lower_case_word[:vowel_index] + "ay"
                )
        elif y_index != -1:
            translation = lower_case_word[y_index:] + lower_case_word[:y_index] + "ay"
        else:
            translation = (
                lower_case_word[vowel_index:] + lower_case_word[:vowel_index] + "ay"
            )
    return translation


def translate(text):
    """ Function that translates a given text to piglatin
    """
    word_list = text.split()
    result = ""
    for word in word_list:
        if len(result):
            result += " " + translate_word(word)
        else:
            result += translate_word(word)
    return result

