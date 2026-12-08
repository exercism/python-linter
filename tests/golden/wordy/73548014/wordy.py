
import re


def answer(question):
    question = question.replace("?", "").replace("What is ", "")

    tokens = question.split()

    if not tokens:
        raise ValueError("syntax error")

    try:
        result = int(tokens[0])
    except ValueError:
        raise ValueError("syntax error")

    tokens = tokens[1:]

    while tokens:
        if tokens[0] == "plus":
            operation = "plus"
            count = 1

        elif tokens[0] == "minus":
            operation = "minus"
            count = 1

        elif tokens[0] == "multiplied" and len(tokens) > 1 and tokens[1] == "by":
            operation = "multiplied"
            count = 2

        elif tokens[0] == "divided" and len(tokens) > 1 and tokens[1] == "by":
            operation = "divided"
            count = 2

        else:
            if tokens[0] in ("cubed", "squared"):
                raise ValueError("unknown operation")
            raise ValueError("syntax error")

        if len(tokens) <= count:
            raise ValueError("syntax error")

        try:
            number = int(tokens[count])
        except ValueError:
            raise ValueError("syntax error")

        if operation == "plus":
            result += number
        elif operation == "minus":
            result -= number
        elif operation == "multiplied":
            result *= number
        elif operation == "divided":
            result //= number

        tokens = tokens[count + 1:]

    return result
