import string
vowels = ('a', 'e', 'i', 'o', 'u')
consonants = tuple([ch for ch in string.ascii_lowercase if ch not in vowels])

def translate(text):
    words = text.split(" ")
    print(words)
    for i in range(len(words)):
        if words[i].startswith(vowels+("xr","yt")):
            print(words[i])
            pass
        elif words[i].startswith("qu"):
            words[i] = words[i][2:] + words[i][:2]
            
        elif words[i].startswith("y"):
            words[i] = words[i][1:] + words[i][:1]
        else:
            while not words[i].startswith(vowels+("y","qu")):
                words[i] = words[i][1:] + words[i][:1]
            if words[i].startswith("qu"):
                words[i] = words[i][2:] + words[i][:2]
        
    phrase = [x + "ay" for x in words]
        
    return " ".join(phrase)

print(translate("quick fast run"))
