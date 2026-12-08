def answer(question):
    if not question.startswith("What is") or not question.endswith("?"):
        raise ValueError("unknown operation")

    content = (
        question.removeprefix("What is")
        .removesuffix("?")
        .replace("multiplied by", "multiplied")
        .replace("divided by", "divided")
        .strip()
    )

    if not content:
        raise ValueError("syntax error")

    tokens = content.split()

    try:
        result = int(tokens[0])
    except (ValueError, IndexError):
        raise ValueError("syntax error")

    i = 1
    valid_ops = {"plus", "minus", "multiplied", "divided"}

    while i < len(tokens):
        op = tokens[i]

        if op not in valid_ops:
            try:
                int(op)
            except ValueError:
                raise ValueError("unknown operation")
            raise ValueError("syntax error")

        if i + 1 >= len(tokens):
            raise ValueError("syntax error")

        try:
            next_val = int(tokens[i + 1])
        except ValueError:
            raise ValueError("syntax error")

        if op == "plus":
            result += next_val
        elif op == "minus":
            result -= next_val
        elif op == "multiplied":
            result *= next_val
        elif op == "divided":
            result //= next_val

        i += 2

    return result