def is_paired(input_string):
    PUSH = {"[": "]", "{": "}", "(": ")"}
    PULL = {"]", "}", ")"}
    stack = []
    for char in input_string:
        if char in PULL and (not stack or char != stack.pop()):
            return False
        char in PUSH and stack.append(PUSH[char])
    return not stack