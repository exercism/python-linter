'''
doc
'''
def abbreviate(words):
    '''
    doc
    '''
    phrase = words.replace('-', ' ').upper()

    return ''.join([(word.strip('.,;?!''_')[0]) for word in phrase.split(' ') if len(word) > 0])
