def is_paired(input_string):
    brackets_map = {
        ')':'(',
        ']':'[',
        '}':'{'
    }
    stack = []
    for char in input_string:
        if char in brackets_map.values():
            stack.append(char)
        elif char in brackets_map.keys():
            if not stack or stack[-1] != brackets_map[char]:
                return False
            stack.pop()
    return (len(stack) == 0)
        
        
