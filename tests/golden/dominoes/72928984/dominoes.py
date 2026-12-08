def is_valid(dominoes):
    DICO = {}
    for d in dominoes:
        DICO[d[0]] = DICO.get(d[0],0) + 1
        DICO[d[1]] = DICO.get(d[1],0) + 1
    return all(DICO[x]%2 == 0 for x in DICO)

def add_chain(dominoes,dominoe,idx,result):
    chain = build_chain(dominoes[:idx]+dominoes[idx+1:],dominoe)
    if chain == []:
        result.append([dominoe])
    for c in chain:
        result.append([dominoe]+c)
    return result

def build_chain(dominoes,prec):
    result = []
    for idx,d in enumerate(dominoes):
        if d[0] == prec[1]:
            result = add_chain(dominoes,d,idx,result)
        if d[1] == prec[1]:
            result = add_chain(dominoes,(d[1],d[0]),idx,result)
    return result
        
def can_chain(dominoes):
    if dominoes == []:
        return []
    if not is_valid(dominoes):
        return None
    result = [dominoes[0]]
    chain = build_chain(dominoes[1:],dominoes[0])
    for c in chain:
        if len(c) == len(dominoes)-1 and c[-1][1] == dominoes[0][0]:
            result += c
            break
    if len(dominoes) != len(result):
        return None
    return result
    
def is_valid_old(dominoes,start=None,end=None):
    DICO = {}
    for d in dominoes:
        DICO[d[0]] = DICO.get(d[0],0) + 1
        DICO[d[1]] = DICO.get(d[1],0) + 1
    if start is not None:
        if DICO.get(start,0)%2 == 0:
            return False
    if end is not None:
        if DICO.get(end,0)%2 == 0:
            return False
    if start is not None and end is not None:
        if len(dominoes)>1 and DICO.get(start,0) == 1 and DICO.get(end,0) == 1 and ((start,end) in dominoes or (end,start) in dominoes):
            return False
    return all(DICO[x]%2 == 0 for x in DICO if (x != start and x != end))

def can_chain_old(dominoes):
    if dominoes == []:
        return []
    if not is_valid(dominoes):
        return None
    result = [dominoes[0]]
    remaining = dominoes[1:]
    count = 0
    added = True
    while remaining != [] and added:
        count += 1
        added= False
        for idx,d in enumerate(remaining):
            potential = remaining[:idx] + remaining[idx+1:]
            if result[-1][1] == d[0] and (potential == [] or is_valid(potential,d[1],result[0][0])):
                result.append(d)
                remaining = potential
                added = True
                continue
            if result[-1][1] == d[1] and (potential == [] or is_valid(potential,d[0],result[0][0])):
                result.append((d[1],d[0]))
                remaining = potential
                added = True
                continue
    if not added:
        return None
    return result
