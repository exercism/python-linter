
"""Translate English text into Pig Latin."""

def translate(text):
    """Return the Pig Latin translation of the given text."""
    words = text.split()
    translated_words = []

    vowels = "aeiou"

    for word in words:
        if word[0] in vowels or word.startswith(("xr", "yt")):
            translated_words.append(word + "ay")
        else:
            index = 0

            while index < len(word):
                if word[index] in vowels:
                    break
                elif word[index:index + 2] == "qu":
                    index += 2
                    break
                elif word[index] == "y" and index > 0:
                    break
                else:
                    index += 1

            translated_words.append(word[index:] + word[:index] + "ay")

    return " ".join(translated_words)

