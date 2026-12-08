def translate(text):
    word_list = text.split(" ")
    count = len(word_list)
    result = ""
    for word in word_list:
        result += translate_word(word)
        if count > 1:
            result += " "
            count -= 1
    return result

def translate_word(word):
    if is_vowel(word[0]) or is_start_xr_or_yt(word):
        return word + "ay"
        
    qu_idx = word.find("qu")
    qu_idx = float("inf") if qu_idx == -1 else qu_idx
    y_idx = word.find("y")
    y_idx = float("inf") if y_idx < 1 else y_idx
    cur_idx = 0
    for letter in word:
        if is_vowel(letter):
            break;
        cur_idx += 1
    
    if cur_idx <= qu_idx and cur_idx <= y_idx:
        return word[cur_idx:] + word[0:cur_idx] + "ay"
    if qu_idx < y_idx:
        return word[qu_idx+2:] + word[0:qu_idx+2] + "ay"
    return word[y_idx:] + word[0:y_idx] + "ay"

def is_vowel(letter):
    return letter in ['a', 'e', 'i', 'o', 'u']

def is_start_xr_or_yt(word):
    start = word[0:2]
    return start == "xr" or start == "yt"