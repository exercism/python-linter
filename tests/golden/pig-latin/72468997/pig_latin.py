VOWELS = "aeiou"
RULE_1_CONST = ["xr", "yt"]
PIG_SYL = "ay"

def translate_word(text):
    result = ""
    # RULE 1
    if text.startswith(tuple(VOWELS) + tuple(RULE_1_CONST)):
        result = text + PIG_SYL
        return result

    # RULE 4

    is_y = text.find("y")
    if is_y > 0 and all([letter not in VOWELS for letter in text[0:is_y]]):
      result = text[is_y:len(text)] + text[0:is_y] + PIG_SYL
      return result
    
    # RULE 3
    is_qu = text.find("qu")
    if is_qu != None and all([letter not in VOWELS for letter in text[0:is_qu]]):
      result = text[is_qu+2:len(text)] + text[0:is_qu+2] + PIG_SYL
      return result
    
    # RULE 2
    print(text)
    for i,value in enumerate(text):
        if value in VOWELS:
            init_consonantes = text[0:i]
            result = text[i:len(text)] + init_consonantes + PIG_SYL
            break
        
    return result

def translate(text):
    words = text.split(" ")
    return " ".join([translate_word(word) for word in words])