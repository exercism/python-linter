def translate(text):
    old_list = text.split(" ") 
    
    new_list = []
    for word in old_list:
        new_list.append(trans(word))
   
    return " ".join(new_list)


def trans(word):
    VOWELS = ['a','e','i','o','u']
    #rule1
    if(word[0] in VOWELS or word.startswith("xr") or word.startswith("yt")):
        word = word



    #rule2
    elif(word[0] not in VOWELS):
        if("qu" in word and word.index("u") == word.index("q")+1): #rule3
            VOWELS.remove('u')
        if("y" in word and word[0] != 'y'): #rule4
            VOWELS.append('y')
        index,length = 0, len(word)
        while word[0] not in VOWELS and index<length:
            word = ''.join([word[1:],word[0]])
            index += 1



    #return
    return ''.join([word,"ay"])

print(translate("apple"))
