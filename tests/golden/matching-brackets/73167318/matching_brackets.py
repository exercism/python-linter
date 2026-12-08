def is_paired(input_string):
    if len(input_string) == 0:
        return True

    pairs = {"(" , ")" , "[" , "]" , "{" , "}"}
    stack = []

    for i in input_string:
        if i in "([{":
            stack.append(i)
        if i in ")]}":
            if stack == []:
                return False
            if i == ")":
                if stack[-1] == "(":
                    stack = stack[:len(stack)-1]
                else:
                    return False
            if i == "]":
                if stack[-1] == "[":
                    stack = stack[:len(stack)-1]
                else:
                    return False
            if i == "}":
                if stack[-1] == "{":
                    stack = stack[:len(stack)-1]
                else:
                    return False

    if stack == []:
        return True
    else:
        return False