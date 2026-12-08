def is_isogram(phrase):
    phrase.strip()
    phrase=phrase.replace("-","")
    phrase=phrase.replace(" ","")
    phrase=phrase.lower()
    count={}
    for lettre in phrase:
        count[lettre] = count.get(lettre, 0) + 1
    for key in count:
        if count[key]>1:
            return False
    return True
