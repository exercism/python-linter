def is_isogram(phrase):
    string = ''
    for word in ''.join(phrase.split('- ')).lower():
        if word==" " or word=="-":
            continue
        if word in string:
            return False
        string+=word
    return True
    pass
