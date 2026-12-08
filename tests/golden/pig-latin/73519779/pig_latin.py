def translate(text):
    text = text.lower()
    words = text.split()
    result = []
    vocal = ["a", "e", "i", "o", "u"]
    cons = ["xr", "yt"]
    for word in words:
        if word[0] in vocal or word[:2] in cons:
            result.append(word + "ay")
            continue
        for i in range(len(word)):
            if word[i] == vocal[4] and word[i - 1] == "q" and i > 0:
                result.append(word[i + 1:] + word[:i + 1] + "ay")
                break
            elif word[i] in vocal:
                result.append (word[i:] + word[:i] + "ay")
                break
            elif word[i] == "y" and i > 0:
                result.append (word[i:] + word[:i] + "ay")
                break
    return " ".join(result)
