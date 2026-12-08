def abbreviate(words):
    words = words.replace('-', ' ')
    word_list = "".join(c for c in words if c.isalpha() or c == " ").split(" ")
    answer =[]
    for c in word_list:
        if c == "":
            continue
        else:
            answer.append(c[0].upper())
    answer_word =""
    for c in answer:
        answer_word+= c
    return answer_word
    
        
