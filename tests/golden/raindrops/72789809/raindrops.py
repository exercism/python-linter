def convert(number):

    Pli = ''
    Pla = ''
    Plo = ''

    if number % 3 != 0 and number % 5 != 0 and number % 7 != 0:
        return str(number)
    if number % 3 == 0:
        Pli = 'Pling'
    else:
        Pli = Pli
        
    if number % 5 == 0:
        Pla = 'Plang'
    else:
        Pla = Pla
    if number % 7 == 0:
        Plo = 'Plong'
    else:
        Plo = Plo

    return Pli + Pla + Plo

    
