def commands(binary_str):
    secret = ["wink", "double blink", "close your eyes", "jump", "reverse"]
    code = []
    binary_split = list(binary_str)
    binary_split.reverse()
    if not "1" in binary_split:
        return []
    for index in range(5):
        if binary_split[index] == "1":
            code.append(secret[index])
    if code[-1] == "reverse":
        code.pop()
        code.reverse()
        return code
    else:
        return code
