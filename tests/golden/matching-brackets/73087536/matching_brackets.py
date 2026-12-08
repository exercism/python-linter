def is_paired(input_string):
    stack = []
    data = {'(':')','[':']','{':'}'}
    
    for char in input_string:
        if char in data.keys():
            stack.append(char)
        elif char in data.values():
            if not stack: 
                return False
            elif data[stack[-1]] == char: 
                stack.pop()
            else: return False

    if stack != []: return False
    return True