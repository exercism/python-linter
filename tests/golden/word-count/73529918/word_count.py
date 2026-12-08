def count_words(sentence):
    result = {}
    if not sentence:
        return result
    text = sentence
    for char in {",","_","\n","!","&","@","$","%","^","&",":",".","\t"}:
        text =  text.replace(char," ")
    text_list = text.split(" ")
    for word in text_list:
        while "'" == word[0:1] or "'" == word[-1:-2]:
            if "'" in word[1:-1]:
                word = word[1:-1]
            else :
                word = word.replace("'","")
        if result.get(word.lower()):
            result[word.lower()] +=  1
        else :
            result[word.lower()] =  1
    for space in {""," "}:
        if result.get(space):
            result.pop(space)
    return result
