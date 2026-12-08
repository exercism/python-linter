def translate(text):
    vowels = ('a', 'e', 'i', 'o', 'u')
    result = []

    for word in text.split():
        if word.lower().startswith(vowels) or word.lower().startswith(('xr', 'yt')):
            result.append(word + 'ay')
            continue
        else:
            for index, char in enumerate(word):
                if char in vowels or char == 'y' and index > 0:
                    if index > 0 and char == 'u' and word[index - 1] == 'q':
                        result.append(word[index+1:] + word[:index+1] + 'ay')
                    else:
                        result.append(word[index:] + word[:index] + 'ay')
                    break
                    
    return " ".join(result)