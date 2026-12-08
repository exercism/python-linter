def commands(binary_str):
    li = ["wink", "double blink", "close your eyes", "jump"]
    lis = []
    s = binary_str[::-1]
    for i in range(4):
        if i<len(s) and s[i] == "1":
            lis.append(li[i])
    if len(s) >= 5 and s[4] == "1":
        lis = lis[::-1]
    return lis
    pass
