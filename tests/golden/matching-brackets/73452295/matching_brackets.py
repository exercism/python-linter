def is_paired(input_string):
    pares = {
        ')': '(',
        ']': '[',
        '}': '{'
    }
    pilha = []

    for char in input_string:
        if char in pares.values():
            pilha.append(char)
        elif char in pares.keys():
            if not pilha or pilha.pop() != pares[char]:
                return False

    return len(pilha) == 0