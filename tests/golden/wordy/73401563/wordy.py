OPERATOR = {
    "plus": lambda a, b: a + b,
    "minus": lambda a, b: a - b,
    "multiplied": lambda a, b: a * b,
    "divided": lambda a, b: a // b,
}

def answer(question):
    words = question[:-1].split(" ")[2:]            # "What is" 제외
    equation = []
    for w in words:
        if is_int(w):
            equation.append(int(w))
        elif w in OPERATOR:
            equation.append(w)
        elif w != "by":                              # "multiplied by"의 by는 무시
            raise ValueError("unknown operation")

    if not equation:
        raise ValueError("syntax error")

    while len(equation) > 1:
        try:
            x_value, operation, y_value, *rest = equation
            result = OPERATOR[operation](x_value, y_value)
        except (ValueError, TypeError, KeyError):
            raise ValueError("syntax error")
        equation = [result, *rest]                   # 계산 결과 + 나머지로 다시 만듦

    return equation[0]

def is_int(s):
    try:
        int(s)
        return True
    except ValueError:
        return False

def check_error(equation):
    while len(equation) > 1:
        try:
           # The questionable/error-prone code goes here,in an indented block
           # It can contain statements, loops, if-else blocks, or other executable code.
           x_value, operation, y_value, *rest = equation
           ...
           ...

        except:
            # Code for what to do when an error gets thrown in the code above.
            # This could be one error, or more complicated logging, error checking and messaging.
            raise ValueError("syntax error")
"""
# if the question contains an unknown operation.
raise ValueError("unknown operation")

# if the question is malformed or invalid.
raise ValueError("syntax error")


while len(equation) > 1:
        try:
           # The questionable/error-prone code goes here,in an indented block
           # It can contain statements, loops, if-else blocks, or other executable code.
           x_value, operation, y_value, *rest = equation
           ...
           ...

        except:
            # Code for what to do when an error gets thrown in the code above.
            # This could be one error, or more complicated logging, error checking and messaging.
            raise ValueError("syntax error")
"""