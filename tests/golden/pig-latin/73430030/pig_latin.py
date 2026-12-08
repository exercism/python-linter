def translate(text):
    resultado = []

    for word in text.split():
        if word.startswith(("a", "e", "i", "o", "u", "xr", "yt")):
            resultado.append(word + "ay")
            continue

        for i, letter in enumerate(word):
            if word[i:i+2] == "qu":
                resultado.append(word[i+2:] + word[:i+2] + "ay")
                break
            elif letter in "aeiou" or (letter == "y" and i > 0):
                resultado.append(word[i:] + word[:i] + "ay")
                break

    return " ".join(resultado)