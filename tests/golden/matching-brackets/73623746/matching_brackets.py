def is_paired(input_string):
    bracket = {'[':']', '{':'}', '(':')'}
    closing_bracket = set(bracket.values())
    result = []

    for char in input_string:
        if char in bracket:
            result.append(bracket[char])
        elif char in closing_bracket:
            if not result or result.pop() != char:
                return False
    return not result