def translate_single(word):
    """
    Rule #1
    If a word begins with a vowel, or starts with "xr" or "yt", add an "ay" sound to the end of the word.
    
    Rule #2
    If a word begins with one or more consonants, 
    first move those consonants to the end of the word and then add an "ay" sound to the end of the word.

    Rule #3
    If a word starts with zero or more consonants followed by "qu", 
    first move those consonants (if any) and the "qu" part to the end of the word, 
    and then add an "ay" sound to the end of the word.

    Rule #4
    If a word starts with one or more consonants followed by "y", 
    first move the consonants preceding the "y"to the end of the word, 
    and then add an "ay" sound to the end of the word.
    """

    vowels = 'aeiou'

    if word[0] not in vowels and word[:2] not in ('xr','yt'):
        while word[0] not in vowels:
            word = word[1:] + word[0] 
            if word[0] == 'y':
                break
        if (word[0] == 'u' and word[-1:] == 'q'):
            word = word[1:] + word[0] 

    return word + 'ay'



def translate(text):
    """
    Translate sentence
    """
    text = text.split()
    piglatin = ''
    for i, text in enumerate(text):
        piglatin += translate_single(text) + ' '

    return piglatin[:-1]