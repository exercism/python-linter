def rows(letter):
    import string
    alphabet = string.ascii_uppercase
    n = alphabet.index(letter)
    diamond = []
    for i in range(n + 1):
        char = alphabet[i]
        outer_spaces = n - i
        if i == 0:
            row = ' ' * outer_spaces + char +' ' * outer_spaces  
        else:
            inter_spaces = 2 * i - 1
            row = (
                ' ' * outer_spaces + char +
                ' ' * inter_spaces + char +
                ' ' * outer_spaces
            )
        diamond.append(row)
    for i in range(n - 1, - 1, - 1):
        diamond.append(diamond[i])
    return diamond