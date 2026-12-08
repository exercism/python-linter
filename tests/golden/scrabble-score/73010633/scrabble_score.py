def score(word):
    word = word.upper()
    count = 0
    for word in word:
        if word in ("A","E","I","O","U","L","N","R","S","T"):
            count += 1
        if word in ("D","G"):
            count += 2
        if word in ("B","C","M","P"):
            count += 3
        if word in ("F","H","V","W","Y"):
            count += 4
        if word == "K":
            count += 5
        if word in ("J","X"):
            count += 8
        if word in ("Q","Z"):
            count += 10
    return count