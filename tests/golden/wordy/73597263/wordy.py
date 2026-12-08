
import re

def answer(question):
    question = question.strip()

    # Check question format
    if not question.startswith("What is ") or not question.endswith("?"):
        raise ValueError("syntax error")

    expression = question[8:-1].strip()

    if not expression:
        raise ValueError("syntax error")

    # Extract numbers and words
    tokens = re.findall(r"-?\d+|[a-zA-Z]+", expression)

    # Validate spacing and tokens
    if " ".join(tokens) != expression:
        raise ValueError("syntax error")

    if not tokens:
        raise ValueError("syntax error")

    # First token must be a number
    try:
        result = int(tokens[0])
    except ValueError:
        raise ValueError("syntax error")

    i = 1

    while i < len(tokens):

        operation = tokens[i]

        # Identify operation
        if operation == "plus":
            operator = "+"

        elif operation == "minus":
            operator = "-"

        elif operation == "multiplied":
            operator = "*"

            if i + 1 >= len(tokens) or tokens[i + 1] != "by":
                raise ValueError("syntax error")

            i += 1

        elif operation == "divided":
            operator = "/"

            if i + 1 >= len(tokens) or tokens[i + 1] != "by":
                raise ValueError("syntax error")

            i += 1

        else:
            if operation.lstrip("-").isdigit():
                raise ValueError("syntax error")

            raise ValueError("unknown operation")

        i += 1

        # Check next number
        if i >= len(tokens):
            raise ValueError("syntax error")

        try:
            number = int(tokens[i])
        except ValueError:
            raise ValueError("syntax error")

        # Perform calculation
        if operator == "+":
            result += number

        elif operator == "-":
            result -= number

        elif operator == "*":
            result *= number

        elif operator == "/":
            if number == 0:
                raise ZeroDivisionError("division by zero")

            result = int(result / number)

        i += 1

    return result
