import operator

OPERATIONS = {
    "plus": operator.add,
    "minus": operator.sub,
    "multiplied": operator.mul,
    "divided": operator.floordiv,
}


def answer(question):
    if not question.startswith("What is") or not question.endswith("?"):
        raise ValueError("unknown operation")

    body = question[len("What is") : -1].strip()
    if not body:
        raise ValueError("syntax error")

    # Normalize two-word operations into single tokens
    body = body.replace("multiplied by", "multiplied").replace("divided by", "divided")
    tokens = body.split()

    # The first token must be an integer
    try:
        result = int(tokens[0])
    except ValueError:
        raise ValueError("syntax error")

    i = 1
    while i < len(tokens):
        op_token = tokens[i]

        # Check if the token is a number instead of an operator (e.g., "What is 1 2?")
        if _is_int(op_token):
            raise ValueError("syntax error")

        # Check if the operator is supported (e.g., "What is 52 cubed?")
        if op_token not in OPERATIONS:
            raise ValueError("unknown operation")

        # Ensure a right-hand operand exists and is a valid integer
        if i + 1 >= len(tokens) or not _is_int(tokens[i + 1]):
            raise ValueError("syntax error")

        result = OPERATIONS[op_token](result, int(tokens[i + 1]))
        i += 2

    return result


def _is_int(value):
    try:
        int(value)
        return True
    except ValueError:
        return False
