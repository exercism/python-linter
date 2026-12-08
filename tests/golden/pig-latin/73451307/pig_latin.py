def translate(text):
    resultado = []

    for word in text.split():
        resultado.append(translate_word(word))

    return ' '.join(resultado)

def translate_word(word):
    import re
    if word.startswith(("a", "e", "i", "o", "u", "xr", "yt")):
        return word + "ay"

    return re.sub(r"^([^aeiouy]*qu|[^aeiouy]+|y[^aeiouy]*)(.*)", r"\2\1ay", word)