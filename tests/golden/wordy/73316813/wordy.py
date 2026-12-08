def answer(question):
    if not question.startswith("What is"):
        raise ValueError("unknown operation")
    if not question.endswith("?"):
        raise ValueError("syntax error")

    question = question[7:-1].strip()
    if not question:
        raise ValueError("syntax error")

    question = question.replace("multiplied by", "multiplied")
    question = question.replace("divided by", "divided")
    equation = question.split()

    valid_ops = {"plus", "minus", "multiplied", "divided"}
    for token in equation:
        if not token.lstrip("-").isdigit() and token not in valid_ops:
            raise ValueError("unknown operation")

    while len(equation) > 1:
        try:
            x_value, operation, y_value, *rest = equation
            x = int(x_value)
            y = int(y_value)
        except ValueError:
            raise ValueError("syntax error")

        if operation == "plus":
            result = x + y
        elif operation == "minus":
            result = x - y
        elif operation == "multiplied":
            result = x * y
        elif operation == "divided":
            result = x // y

        equation = [result] + rest

    try:
        return int(equation[0])
    except ValueError:
        raise ValueError("syntax error")