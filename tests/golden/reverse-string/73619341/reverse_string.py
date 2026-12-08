def reverse(text):
    stack = []
    for c in text:
        stack.append(c)

    result = ""
    while stack:
        result += stack.pop()

    return result

