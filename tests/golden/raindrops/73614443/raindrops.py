def convert(number):
    res = ''
    dthr = (number % 3 == 0)
    dfiv = (number % 5 == 0)
    dsvn = (number % 7 == 0)

    if not dthr and not dfiv and not dsvn:
        res = str(number)
    if dthr:
        res += 'Pling'
    if dfiv:
        res += 'Plang'
    if dsvn:
        res += 'Plong'

    return res
        
