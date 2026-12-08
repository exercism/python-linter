'''
doc
'''
def abbreviate(words):
    '''
    doc
    '''
    phrase = words.strip('.,;?!''_').replace('-', ' ')

    return ''.join([word.strip('.,;?!''_')[0] for word in phrase.upper().split(' ') if len(word) > 0])
