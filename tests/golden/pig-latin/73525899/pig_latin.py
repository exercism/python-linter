def translate(text):
    vowels = ("a","e","i","o","u")
    consonants = ("b", "c", "d", "f", "g", "h", "j", "k", "l", "m",
                   "n", "p","q", "r", "s", "t", "v", "w", "x", "z")

    palabras = text.split()
    resultado = []

    for text in palabras:
        i = 0
        primerasletras = ""

        if text.startswith(("xr", "yt")) or text.startswith(vowels):
            resultado.append(text + "ay")
            continue

        while i < len(text) and (text[i] in consonants or (text[i] == "y" and i == 0)):
            if text[i:i+2] == "qu":
                primerasletras += "qu"
                i += 2
                continue

            primerasletras += text[i]
            i += 1

        text = text[i:] + primerasletras + "ay"
        resultado.append(text)

    return " ".join(resultado)