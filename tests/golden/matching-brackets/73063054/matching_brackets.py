def is_paired(input_string):
    leftbrackets = '({['
    rightbrackets = ')]}'
    stack = []
    for char in input_string:
        if char in leftbrackets:
            if char == '(':
                stack.append(')')
            if char == '[':
                stack.append(']')
            if char == '{':
                stack.append('}')
        if char in rightbrackets:
            if stack == []:
                return False
            elif char != stack[-1]:
                return False
            else:
                stack.pop()
    return stack == []
    
            
