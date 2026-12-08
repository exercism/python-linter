def is_isogram(phrase):
    text = set()
    for i in phrase.lower():
        if i in (' ', '-'):
            continue
        if i in text:
            return False
        text.add(i)
    return True
    
