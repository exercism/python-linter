
alphabet='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def rows(letter):
    index=alphabet.index(letter)
    length=2*index+1
    letters=alphabet[:index+1]
    storage=[]
    for number, letter in enumerate(letters):
        if letter=='A':
            
            storage.append(' '*(len(letters)-1-number)+letter+' '*(len(letters)-1-number))
        else:
            storage.append(' '*(len(letters)-1-number)+letter+' '*(2*number-1)+letter+' '*(len(letters)-1-number))
    reverse=storage.copy()

    reverse.reverse()
    reverse.pop(0)
    return storage+reverse
        