def is_paired(input_string):

    matching = {"]": "[", ")": "(", "}": "{"} 

    stack = list()
    for ch in input_string:
        if ch == "}" or ch == ")" or ch == "]":
            if len(stack) and matching.get(ch) == stack.pop():
                continue
            else:
                return False

        elif ch == "{" or ch == "(" or ch == "[":
            stack.append(ch)

    return len(stack) == 0

