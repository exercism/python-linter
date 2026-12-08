VOWELS = {"a", "e", "i", "o", "u"}


def _translate_word(word: str) -> str:
    # Rule 1 & Rule 4 prefix: starts with a vowel, or "xr", or "yt"
    if word[0] in VOWELS or word.startswith(("xr", "yt")):
        return f"{word}ay"

    # Rule 2 & Rule 3: move leading consonants (including "qu" or consonant + "qu")
    # Rule 4: 'y' acts as a vowel after a consonant cluster or as the 2nd letter in a 2-letter word
    for index in range(len(word)):
        char = word[index]

        if char == "y" and index > 0:
            if index == 1 and len(word) == 2:
                return f"{word[index:]}{word[:index]}ay"
            if all(ch not in VOWELS and ch != "y" for ch in word[:index]):
                return f"{word[index:]}{word[:index]}ay"

        if char in VOWELS:
            if char == "u" and index > 0 and word[index - 1] == "q":
                return f"{word[index + 1:]}{word[:index + 1]}ay"
            return f"{word[index:]}{word[:index]}ay"

    return f"{word}ay"


def translate(text: str) -> str:
    return " ".join(_translate_word(word) for word in text.split()
                   )