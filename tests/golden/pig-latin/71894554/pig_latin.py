vowel_str = "aieouAIEOU"
vowel_list = list(vowel_str)

def find_first_vowel_index(text):
    for index,char in enumerate(text):
        if char in vowel_list:
            return index
    return -1

def translate(text):
    new_list = list()
    translated_list = list()
    if " " in text:
        new_list = text.split()
    else:
        new_list = [text]

    for word in new_list:
        translated_list.append(translate_word(word))

    return " ".join(translated_list)            


def translate_word(text):

    global vowel_list
    
    new_txt = ""

    index_xr = text.find("xr")
    index_yt = text.find("yt")
    index_qu = text.find("qu")
    index_y = text.find("y")
    index_first_vowel = find_first_vowel_index(text)

    #print(f"{index_first_vowel} -- {index_qu}")
    
    if index_first_vowel == 0 or index_xr == 0 or index_yt == 0: 
        """RULE1
        If a word begins with a vowel, or starts with "xr" or "yt", add an "ay" sound to the end of the word.
            For example:

            "apple" -> "appleay" (starts with vowel)
            "xray" -> "xrayay" (starts with "xr")
            "yttria" -> "yttriaay" (starts with "yt")
        """
        new_txt = text+"ay"
    
    elif (index_first_vowel > 0 and index_qu == -1) or (index_first_vowel > 0 and index_first_vowel < index_qu ):
        """RULE 2
        If a word begins with one or more consonants, 
        first move those consonants to the end of the word and then add an "ay" sound to the end of the word.
    
            For example:
    
            "pig" -> "igp" -> "igpay" (starts with single consonant)
            "chair" -> "airch" -> "airchay" (starts with multiple consonants)
            "thrush" -> "ushthr" -> "ushthray" (starts with multiple consonants)
        """
        new_txt = text[index_first_vowel:] + text[:index_first_vowel] + "ay"
    elif index_qu > -1: #-1 is not found
        """RULE 3
        If a word starts with zero or more consonants followed by "qu", first move those consonants (if any) 
        and the "qu" part to the end of the word, and then add an "ay" sound to the end of the word.

            For example:

            "quick" -> "ickqu" -> "ickquay" (starts with "qu", no preceding consonants)
            "square" -> "aresqu" -> "aresquay" (starts with one consonant followed by "qu")
        """
        new_txt = text[index_qu+2:] + text[:index_qu+2] + "ay"
    elif index_y > -1:
        """RULE 4
        If a word starts with one or more consonants followed by "y", 
        first move the consonants preceding the "y"to the end of the word, 
        and then add an "ay" sound to the end of the word.

            Some examples:

            "my" -> "ym" -> "ymay" (starts with single consonant followed by "y")
            "rhythm" -> "ythmrh" -> "ythmrhay" (starts with multiple consonants followed by "y")
        """
        new_txt = text[index_y:] + text[:index_y] + "ay"

    return new_txt


