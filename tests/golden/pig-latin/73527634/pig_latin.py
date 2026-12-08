def translate(text):
    def translate_word(text:str)->str:
        VOWELS = "aeiou"
    
        word = text
        if not word:
            return word
        w = word.lower()
    
        # 规则 1：元音 / xr / yt 开头
        if w[0] in VOWELS or w.startswith(("xr", "yt")):
            out = w + "ay"
    
        # 规则 2：辅音簇整体前移
        else:
            i = 0
            while i < len(w) and (w[i] not in VOWELS):
                if w[i] == 'y':
                    break
                elif w[i] == 'q' and w[i+1] == 'u':
                    break
                else:
                    i += 1
            if w[i:].startswith("qu"):
                out = w[i+2:] + w[:i] + "quay"
            elif w[i:].startswith("y"):
                if i == 0:
                    out = w[1:] + "yay"
                else:
                    out = w[i:] + w[:i] + "ay"
            else:
                out = w[i:] + w[:i] + "ay"
    
        # 保留原词大小写
        if word.isupper():
            return out.upper()
        return out[0].upper() + out[1:] if word[0].isupper() else out

    result = ""
    for word in text.split(" "):
        result += " " + translate_word(word)
    return result.strip()
