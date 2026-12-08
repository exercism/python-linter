def is_pangram(sentence):
    #Manipulate string

    #Case doesnt matter. make all lower for easier matching
    sentence = sentence.lower()

    #remove white space and commas around text
    sentence = sorted((sentence).strip('  ,'))

    #sort letters alphabetically and join all letters together
    sentence = ''.join(sorted(sentence))

    sentence = sentence.replace('""', "").replace("''","")

    #remove all white space and commas around text again
    sentence = sentence.strip('  ,')

    #remove all duplicated letters
    sentence = ''.join(dict.fromkeys(sentence))

    alphabets = ("abcdefghijklmnopqrstuvwxyz")
    #26 letters in alphabet
    if alphabets in sentence:
        return True
    else:
        return False
