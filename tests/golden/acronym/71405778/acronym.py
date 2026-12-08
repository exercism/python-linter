'''
doc
'''
def abbreviate(words):
    '''
    doc
    '''

    def reduce(word):
        if len(word) > 0:
            return word.strip('.,;?!''_')[0:1]
        return ''
            
    phrase = words.replace('-', ' ').upper()

    pieces = phrase.split(' ')

    return ('{}' * len(pieces)).format(*map(reduce, pieces))

    #result = [reduce(word) for word in phrase.split(' ')]

    #return ''.join(result)
    #return ''.join((word.strip('.,;?!''_')[0] for word in phrase.split(' ') if len(word) > 0])
