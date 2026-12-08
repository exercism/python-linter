correct_parenthesis = {'(': ')', '[': ']', '{': '}'}

def is_paired_substring(input_string: str):
    if input_string[0] not in correct_parenthesis.keys():
        return False
    
    current_imbalance = 0
    closing_bracket_index = 0
    for index, char in enumerate(input_string[1:]):
        if char == input_string[0]:
            current_imbalance += 1
            continue
        if char == correct_parenthesis[input_string[0]] and current_imbalance == 0:
            closing_bracket_index = index + 1
            break
        if char == correct_parenthesis[input_string[0]] and current_imbalance > 0:
            current_imbalance -= 1
            continue
    
    if closing_bracket_index == 0:
        return False

    if closing_bracket_index == 1:
        if len(input_string) > 2:
            return is_paired_substring(input_string[2:])
        
        return True
    
    if closing_bracket_index != -1:
        return is_paired_substring(input_string[1:closing_bracket_index])
        
    return False
        

    
def is_paired(input_string):
    if not input_string:
        return True
    
    filtered_string = [char for char in input_string if char in [*correct_parenthesis.keys(), *correct_parenthesis.values()]]
    
    return is_paired_substring(''.join(filtered_string))
