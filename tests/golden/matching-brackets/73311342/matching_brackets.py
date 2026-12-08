def is_paired(input_string):
    pairs = {")" : "(", "}" : "{", "]" : "["}
    stack = []
    for char in input_string:
        if char in list(pairs.values()):
            stack.append(char)
        elif char in list(pairs.keys()):
            if not stack or stack.pop() != pairs[char] :
                return False
    return len(stack) == 0