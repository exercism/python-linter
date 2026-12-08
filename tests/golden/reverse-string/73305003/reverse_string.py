def reverse(text):
    list=[*text]
    list.reverse()
    ret=""
    for ch in list:
        ret+=ch
    return ret
