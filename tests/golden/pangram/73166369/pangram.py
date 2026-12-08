def is_pangram(sentence):
    alphabet = ["q","w","e","r","t","y","u","i","o","p","a","s","d","f","g","h","j","k","l","z","x","c","v","b","n","m"]

    sentence = sentence.lower()

    while alphabet != []:
        if sentence == "":
            return False
        if sentence[0] in alphabet:
            alphabet.remove(sentence[0])
            
        sentence = sentence[1:]

            
        
    return True
