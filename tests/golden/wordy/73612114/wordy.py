"""Parse and evaluate simple math word problems."""


def answer(question):
    """Evaluate a math question from left to right."""
    if not question.startswith("What is ") or not question.endswith("?"):
        raise ValueError("syntax error")

    tokens = question[8:-1].split()
    if not tokens:
        raise ValueError("syntax error")

    try:
        result = int(tokens[0])
    except ValueError as error:
        raise ValueError("syntax error") from error

    index = 1

    while index < len(tokens):
        operation = tokens[index]

        if operation in {"plus", "minus"}:
            index += 1
        elif operation in {"multiplied", "divided"}:
            if index + 1 >= len(tokens) or tokens[index + 1] != "by":
                raise ValueError("syntax error")
            operation = "multiply" if operation == "multiplied" else "divide"
            index += 2
        else:
            try:
                int(operation)
            except ValueError as error:
                raise ValueError("unknown operation") from error
            raise ValueError("syntax error")

        if index >= len(tokens):
            raise ValueError("syntax error")

        try:
            operand = int(tokens[index])
        except ValueError as error:
            raise ValueError("syntax error") from error

        if operation == "plus":
            result += operand
        elif operation == "minus":
            result -= operand
        elif operation == "multiply":
            result *= operand
        else:
            result //= operand

        index += 1

    return result