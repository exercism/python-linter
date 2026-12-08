def find_anagrams(word, candidates):
    expected = []
    word = word.lower()
    for i in candidates:
        i2 = i.lower()
        lw = []
        rw = []
        for i1 in i2:
            lw.append(i1)
        for i1 in word:
            rw.append(i1)
        if len(word)!=len(i2):
            continue
        if word==i2:
            continue
        for j in i2:
            for l in rw:
                if j==l:
                    lw.remove(j)
                    rw.remove(j)
                    break
        if len(lw)!=0:
            continue
        else:
            expected.append(i)
    return expected
                
    pass
