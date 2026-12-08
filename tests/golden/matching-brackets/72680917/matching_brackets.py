"""Matching Brackets"""
def is_paired(input_string):
    """Returns True/False if string balanced or not"""
    filo = []
    for char in input_string:
        if char in "{[(":
            filo.append(char)
        if char in ")]}" and not filo:
            return False
        if char in ")]}" and filo:
            bracket = filo.pop()
            if bracket == "{" and char != "}":
                return False
            if bracket == "[" and char != "]":
                return False
            if bracket == "(" and char != ")":
                return False
        
    if len(filo):
        return False
    return True
