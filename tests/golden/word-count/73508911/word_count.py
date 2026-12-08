import string
def count_words(sentence):
    sentence_lower = sentence.lower() 

    for char in sentence_lower:
        if char in string.ascii_lowercase or char == "'" or char.isdigit():
            continue
        else:
            sentence_lower = sentence_lower.replace(char," ") 
    
    
    words = sentence_lower.split()
    word_count ={}
    for word in words:
        naked_word = word.strip("'")
        if naked_word == "":
            continue
        if naked_word in word_count:
            word_count[naked_word] += 1
        else:
            word_count[naked_word] = 1
    return word_count