'''
Bob exercice
'''
def response(hey_bob):
    '''
    Bob answer
    '''
    hey_bob = str.strip(hey_bob)
    if hey_bob.endswith('?') and str.isupper(hey_bob):
        return "Calm down, I know what I'm doing!"
    if hey_bob.endswith('?'):
        return "Sure."
    if str.isupper(hey_bob):
        return 'Whoa, chill out!'
    if not len(hey_bob):
        return "Fine. Be that way!"
    return "Whatever."
