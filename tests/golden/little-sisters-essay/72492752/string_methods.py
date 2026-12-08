


title ="fish sre cold blooded"
def capitalize_title(title):
    result = ""
    for i, char in enumerate(title):
        if i == 0 or " " == title[i-1]:
            result += char.upper()
        else:
            result = result + char
    return result

sentence = "Fittonia are nice"    
def check_sentence_ending(sentence):
    result = ""
    for i, char in enumerate(sentence):
        if sentence[-1] == ".":
            return True
        else:
            return False

def clean_up_spacing(sentence):
    for i, char in enumerate(sentence):
        if " " == 0 and " " == 1:
            sentence = sentence.replace("  ","")
        else:
            sentence = sentence.replace("  ","")
    return sentence
    


def replace_word_choice(sentence, old_word, new_word):
    if old_word in sentence:
        sentence = sentence.replace(old_word,new_word)
    else:
        sentence = sentence.replace(old_word,new_word)
    return sentence
