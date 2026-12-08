SUBLIST = 1
SUPERLIST = 2
EQUAL = 3
UNEQUAL = 4


def sublist(m,n) :
    a = ""
    b = ""
    for i in range(len(m)) :
        a += str(m[i])+"γ"
    for i in range(len(n)) :
        b += str(n[i])+"γ"
    x = None
    global SUBLIST,SUPERLIST,EQUAL,UNEQUAL
    if a == b :
        x = EQUAL
    elif a in b or a == "" :
        x = SUBLIST
    elif b in a or b == "" :
        x = SUPERLIST
    else :
        x = UNEQUAL
    return x