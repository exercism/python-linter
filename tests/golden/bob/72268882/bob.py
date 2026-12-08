'''Respostas de Bob'''
def response(hey_bob):
    '''Primeiro se que responde Sure a qualquer pergunta.'''
    # No [-n] o menos corresponde aos ultimos caractéres, no códico eu verifico o ultimo caractere.
    fim_de_texto = hey_bob[-1] 
    if fim_de_texto == '?' in hey_bob:
        return 'Sure.'
    if hey_bob.isupper():
        return 'Whoa, chill out!'
    return 'Whatever'
