def answer(question):
    words = [x for x in question.lower().replace("what is", "").replace("by", "").strip("?").split(" ") if x]
    if any([x not in ["multiplied", "divided", "plus", "minus", "by"] and not x.strip("-").isnumeric() for x in words]):
        raise ValueError("unknown operation")
    if not len(words) or (len(words) and not words[-1].strip("-").isnumeric()) or words[0].isalpha():
        raise ValueError("syntax error")
    res = int(words.pop(0))
    op = None
    n = 0
    syntax = "op"
    while len(words) > 0:
        last = words.pop(0)
        if syntax == "op" and last.isalpha():
            op = last
            syntax = "num"
        elif syntax == "num" and last.strip("-").isnumeric():
            n = int(last)
            if op == "multiplied":
                res *= n
            elif op == "divided":
                res /= n
            elif op == "plus":
                res += n
            elif op == "minus":
                res -= n
            syntax = "op"
        else:
            syntax = "wrong"
        if syntax == "wrong":
            raise ValueError("syntax error")
    return res