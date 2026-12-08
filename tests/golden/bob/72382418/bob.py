'''Respostas de Bob'''
def response(hey_bob):
    '''Primeiro se que responde Sure a qualquer pergunta.'''
    hey_bob_not_space = hey_bob
    # No [-n] o menos corresponde aos ultimos caractéres, no códico eu verifico o ultimo caractere.
    fim_de_texto = hey_bob_not_space[-1] 
    
    # Se a variavél só tem espaços com o .isspace() ; Verifica se não 
    if hey_bob.isspace() or not hey_bob:
        return 'Fine. Be that way!'

    # Combinação das duas estruturas de decisão acima com o and.
    elif hey_bob.isupper() and (fim_de_texto == '?' in hey_bob):
        return "Calm down, I know what I'm doing!"

    # Verifica se a ultima letra é igual a ?.
    elif fim_de_texto == '?' in hey_bob:
        return 'Sure.'

    # .isupper() é uma função do python que verifica se o texto todo está em caixa alta.
    elif hey_bob.isupper():
        return 'Whoa, chill out!'
    
    return 'Whatever.'
