PUNCTUATION = " ?,.;/:!&#'{([-ˋ_\@)]=+%'"

def tranpose(mat):
    return ["".join([mat[i][j] for i in range(len(mat))]) for j in range(len(mat[0]))]
    
def cipher_text(plain_text):
    txt = plain_text.lower()
    for p in PUNCTUATION:
        txt = txt.replace(p,"")
    if len(txt) < 2:
        return txt
    c = int(len(txt)**0.5)
    r = c
    while c*r < len(txt):
        if r == c:
            c+= 1
        else:
            r+= 1
    txt += " " * (c*r - len(txt))
    mat = [txt[i*c:(i+1)*c] for i in range(r)]
    return " ".join(tranpose(mat))
    
        
    
