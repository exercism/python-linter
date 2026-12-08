'''
doc
'''
def abbreviate(words):
    '''
    doc
    '''

    def reduce(word):
        if len(word) > 0:
            stripped_word = word.strip('.,;?!''_')
            return stripped_word[0]
        return ''
            
    phrase = words.replace('-', ' ').upper()

    mots = phrase.split(' ')
    return ''.join(reduce(mot) for mot in mots)
                   
    #return ('{}' * len(pieces)).format(*map(reduce, pieces))

    #result = [reduce(word) for word in phrase.split(' ')]

    #return ''.join(result)
    #return ''.join((word.strip('.,;?!''_')[0] for word in phrase.split(' ') if len(word) > 0])
