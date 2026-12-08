
def answer(question):
    if not question.startswith("What is ") or not question.endswith("?"):
        raise ValueError("syntax error")

    equation = question[8:-1].split()

    if not equation:
        raise ValueError("syntax error")

    # Get the first number
    try:
        result = int(equation.pop(0))
    except ValueError:
        raise ValueError("syntax error")

    while equation:
        operation = equation.pop(0)

        # Identify the operation
        if operation == "plus":
            operator = "+"
        elif operation == "minus":
            operator = "-"
        elif operation == "multiplied":
            if not equation or equation.pop(0) != "by":
                raise ValueError("syntax error")
            operator = "*"
        elif operation == "divided":
            if not equation or equation.pop(0) != "by":
                raise ValueError("syntax error")
            operator = "/"
        else:
            if operation.lstrip("-").isdigit():
                raise ValueError("syntax error")
            raise ValueError("unknown operation")

        # Get the next number
        if not equation:
            raise ValueError("syntax error")

        try:
            number = int(equation.pop(0))
        except ValueError:
            raise ValueError("syntax error")

        # Perform calculation from left to right
        if operator == "+":
            result += number
        elif operator == "-":
            result -= number
        elif operator == "*":
            result *= number
        elif operator == "/":
            if number == 0:
                raise ValueError("syntax error")

            quotient = abs(result) // abs(number)
            result = -quotient if (result < 0) != (number < 0) else quotient

    return result
