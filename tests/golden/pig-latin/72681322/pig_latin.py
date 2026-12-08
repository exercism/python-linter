def translate(text):
    vowel = ["a", "e", "i", "o", "u"]
    special = ["y"]
    phrase = text.split()
    new_phrase = []
    for text in phrase:
        if text[0] in vowel or text.startswith(("xr", "yt")):
            text += "ay"
        elif text.startswith("y"):
            text = text[1:] + "yay"
        elif "qu" in text:
            for letter in text:
                if letter in vowel and letter != "u":
                    vowel_index = text.find(letter)
            index = text.find("u") + 1
            if vowel_index < index:
                index = vowel_index
            text = text[index:] + text[:index] + "ay"
        else:
            pig_arr = []
            for letter in text:
                if not letter in vowel and not letter == "y":
                    pig_arr.append(letter)
                    text = text[1:]
                else:
                    break
            text = text + "".join(pig_arr) + "ay"
        new_phrase.append(text)
    return " ".join(new_phrase)