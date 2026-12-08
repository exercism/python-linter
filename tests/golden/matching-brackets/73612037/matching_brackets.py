"""matching brackets"""
def brackets_match(bracket1, bracket2):
    """check if a bracket pair match"""
    bracket_pairs = {
        '(': ')',
        '[': ']',
        '{': '}'
    }
    return bracket_pairs[bracket1] == bracket2
    
def is_paired(input_string):
    """check if all brackets match"""
    brackets = []
    for character in input_string:
        if character in ['(', '[', '{']:
            brackets.append(character)
        if character in [')', ']', '}']:
            if len(brackets) == 0 or not brackets_match(brackets.pop(), character):
                return False
    return len(brackets) == 0
        
