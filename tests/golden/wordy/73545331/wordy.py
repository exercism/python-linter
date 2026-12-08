
def answer(question):
    if not question.startswith("What is ") or not question.endswith("?"):
        raise ValueError("syntax error")

    words = question[8:-1].split()

    if not words:
        raise ValueError("syntax error")

    try:
        result = int(words[0])
    except ValueError:
        raise ValueError("syntax error")

    i = 1

    while i < len(words):
        operation = words[i]

        if operation in ("multiplied", "divided"):
            if i + 2 >= len(words) or words[i + 1] != "by":
                raise ValueError("syntax error")
            number_index = i + 2

        elif operation in ("plus", "minus"):
            number_index = i + 1

        else:
            if operation.lstrip("-").isdigit():
                raise ValueError("syntax error")
            raise ValueError("unknown operation")

        if number_index >= len(words):
            raise ValueError("syntax error")

        try:
            number = int(words[number_index])
        except ValueError:
            raise ValueError("syntax error")

        if operation == "plus":
            result += number

        elif operation == "minus":
            result -= number

        elif operation == "multiplied":
            result *= number

        elif operation == "divided":
            if number == 0:
                raise ValueError("syntax error")
            result //= number

        i = number_index + 1

    return result
