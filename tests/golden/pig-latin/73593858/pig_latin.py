def translate(text):
    def pig_latin(word):
        vowels = "aeiou"

        if word[0] in vowels or word.startswith(("xr", "yt")):
            return word + "ay"

        for i in range(len(word)):
            if word[i] in vowels or (word[i] == "y" and i > 0):
                if word[i] == "u" and i > 0 and word[i - 1] == "q":
                    i += 1
                return word[i:] + word[:i] + "ay"

        return word + "ay"

    return " ".join(pig_latin(word) for word in text.split())