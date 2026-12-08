'''
doc
'''
def abbreviate(words):
    '''
    doc
    '''
    phrase = words.replace('-', ' ').upper()

    def reduce(word):
        if len(word) > 0:
            return word.strip('.,;?!''_')[0:1]
        return ''

    result = [reduce(word) for word in phrase.split(' ')]

    return ''.join(result)
    #return ''.join((word.strip('.,;?!''_')[0] for word in phrase.split(' ') if len(word) > 0])
