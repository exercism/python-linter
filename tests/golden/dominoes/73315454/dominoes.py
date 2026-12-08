def can_chain(remaining_dominos, chain=[]):
    if not remaining_dominos:
        # check if the last is the same as the first
        return chain if chain and chain[0][0] == chain[-1][1] else []
    # get the rightest number from the chain and else set the start value
    end_number = chain[-1][1] if chain else remaining_dominos[0][1]
    # go over all stones
    for idx, domino in enumerate(remaining_dominos):
        # check if the next stone has the end number on its plate
        if end_number in domino:
            # run the recursive code with the dominos without the current stone and the extended chain
            new_chain = can_chain(remaining_dominos[:idx] + remaining_dominos[idx + 1:], chain + [domino if domino[0] == end_number else domino[::-1]])
            if new_chain:
                # return the chain if we found a solution
                return new_chain