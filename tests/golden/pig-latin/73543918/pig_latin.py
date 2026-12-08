
def translate(text):
    words = text.split()
    result = []

    for word in words:
        if word[0] in "aeiou" or word.startswith(("xr", "yt")):
            new_word = word + "ay"

        else:
            i = 0

            while i < len(word):
                if word[i:i+2] == "qu":
                    i += 2
                    break
                elif word[i] in "aeiou":
                    break
                elif word[i] == "y" and i > 0:
                    break
                else:
                    i += 1

            new_word = word[i:] + word[:i] + "ay"

        result.append(new_word)

    return " ".join(result)

