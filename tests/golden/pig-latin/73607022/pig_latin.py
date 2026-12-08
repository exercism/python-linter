def translate(text):
    vowels = "aeiou"
    result = []

    text = text.strip()

    for word in text.split():

        if not (word[0] in vowels or word[:2] in ["xr", "yt"]):

            for char in range(len(word)):

                if word[char:char+2] == "qu":
                    continue

                if word[char] in vowels or (char > 0 and word[char] == "y"):

                    if word[char-1:char+1] == "qu":
                        char += 1

                    word = word[char:] + word[:char]
                    break

        result.append(word + "ay")

    return " ".join(result)