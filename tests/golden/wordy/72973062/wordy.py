import re
OPERANDS = ("plus", "minus", "multiplied", "divided")
def answer(question):
    match = re.fullmatch(r"What is (.*)\?", question)
    if match:
        math_exp = match.group(1)
        tokens = math_exp.split()
        if not len(tokens):
            raise ValueError("syntax error")
        operand = None
        init = False
        for token in tokens:
            if token == "by":
                continue
            if token.isdigit() or (token.startswith("-") and token[1:].isdigit()):
                num = int(token)
                if operand == "plus":
                    result += num
                elif operand == "minus":
                    result -= num
                elif operand == "multiplied":
                    result *= num
                elif operand == "divided":
                    result /= num
                elif operand is None and not init:
                    result = num
                    init = True
                else:
                    raise ValueError("syntax error") 
                operand = None
            elif token in OPERANDS:
                if operand is not None or not init:
                    raise ValueError("syntax error") 
                operand = token 
            else:
                raise ValueError("unknown operation")
        if operand is not None:
            raise ValueError("syntax error")
    else:
        raise ValueError("syntax error")
    return result

