def is_paired(input_string):
    brackets = {
        "(":")",
        "[":"]",
        "{":"}"
    }
    stack = []
    text = " ".join(char for char in input_string if char in "()[]{}")
    for char in input_string:
        if char in brackets:
            stack.append(char)
        elif char in ")]}":
            if not stack or brackets[stack.pop()] != char:
                return False
    return not len(stack)