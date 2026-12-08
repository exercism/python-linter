def is_pangram(sentence):
    sentence = sentence.lower()
  
    alphabet = ["a","b","c","d","e","f",'g','h',"i",'j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']

    for i in range(0 , len(sentence)):
        for j in alphabet:
            if sentence[i] == j:
                alphabet.remove(j)
            

    if alphabet == []:
        return True
    else :
        return False