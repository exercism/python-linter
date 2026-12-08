import string
def count_words(sentence):
    sentence = sentence.lower() 

    for char in sentence:
        if char in string.ascii_lowercase or char == "'" or char.isdigit():
            continue
        else:
            sentence = sentence.replace(char," ") 
    
    
    words = sentence.split()
    word_count ={}
    for word in words:
        word = word.strip("'")
        if word == "":
            continue
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
    return word_count