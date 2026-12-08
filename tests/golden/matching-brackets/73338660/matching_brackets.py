def is_paired(input_string):
    brackets = {
        ')':'(',
        '}':'{',
        ']':'['
    }
    left_bracket = []

    for char in input_string:
        if char in brackets.values():
            left_bracket.append(char)
            continue 
        if char in brackets.keys():
            if left_bracket and brackets[char] == left_bracket[-1]:
                left_bracket.pop()
                continue 
            return False
    return True if not left_bracket else False