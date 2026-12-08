"Domino train function"


def can_chain(dominoes):
    outdominoes = []
    check = len(dominoes)
    if not dominoes: return dominoes

    number_check = ""
    for domino in dominoes:
        for number in domino:
            number_check += str(number)
    for number2 in number_check:
        if not (number_check.count(number2) % 2 == 0): return None

    if len(dominoes) == 1: return dominoes

    end = 0
    while dominoes != [] and end != 10:
        for domino in dominoes:
            if len(outdominoes) >= 1:
                if outdominoes[-1][-1] == domino[0]:
                    dominoes.remove(domino)
                    outdominoes.append(domino)
                elif outdominoes[-1][-1] == domino[-1]:
                    dominoes.remove(domino)
                    outdominoes.append(domino[::-1])
                else:
                    continue
            else:
                outdominoes.append(dominoes.pop(0))
        end += 1
    
    dominoes[:] = outdominoes
    return dominoes if check == len(dominoes) else None
        