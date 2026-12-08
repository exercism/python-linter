




def answer(question):
    if not question.startswith("What is ") or not question.endswith("?"):
        raise ValueError("syntax error")

    question = question[8:-1]
    words = question.split()

    if len(words) == 0:
        raise ValueError("syntax error")

    numbers = []
    operators = []

    i = 0

    while i < len(words):

        # Read number
        try:
            numbers.append(int(words[i]))
        except ValueError:
            if words[i] in ("plus", "minus", "multiplied", "divided"):
                raise ValueError("syntax error")
            raise ValueError("unknown operation")

        i += 1

        if i < len(words):

            if words[i] == "plus":
                operators.append("+")
                i += 1

            elif words[i] == "minus":
                operators.append("-")
                i += 1

            elif words[i] == "multiplied":
                if i + 1 >= len(words) or words[i + 1] != "by":
                    raise ValueError("unknown operation")
                operators.append("*")
                i += 2

            elif words[i] == "divided":
                if i + 1 >= len(words) or words[i + 1] != "by":
                    raise ValueError("unknown operation")
                operators.append("/")
                i += 2

            else:
                try:
                    int(words[i])
                    raise ValueError("syntax error")
                except ValueError as e:
                    if str(e) == "syntax error":
                        raise
                    raise ValueError("unknown operation")

    if len(numbers) != len(operators) + 1:
        raise ValueError("syntax error")

    # Calculate from left to right
    result = numbers[0]

    for i in range(len(operators)):

        if operators[i] == "+":
            result += numbers[i + 1]

        elif operators[i] == "-":
            result -= numbers[i + 1]

        elif operators[i] == "*":
            result *= numbers[i + 1]

        elif operators[i] == "/":
            if numbers[i + 1] == 0:
                raise ZeroDivisionError("division by zero")
            result = int(result / numbers[i + 1])

    return result
