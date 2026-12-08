import operator

OPERATIONS = {
    "plus": operator.add,
    "minus": operator.sub,
    "multiplied by": operator.mul,
    "divided by": operator.floordiv if False else operator.truediv,
}


def answer(question: str) -> int:
    # 1. Must start with "What is" and end with "?"
    if not (question.startswith("What is") and question.endswith("?")):
        raise ValueError("unknown operation")

    # 2. Strip prefix, question mark, and whitespace
    text = question[7:-1].strip()
    if not text:
        raise ValueError("syntax error")

    # 3. Standardize multi-word operations to single tokens
    text = text.replace("multiplied by", "multiplied_by")
    text = text.replace("divided by", "divided_by")

    tokens = text.split()

    # 4. First token must be a number
    try:
        total = int(tokens[0])
    except ValueError:
        raise ValueError("syntax error")

    # 5. Process remaining tokens in (operator, number) pairs
    i = 1
    while i < len(tokens):
        op_token = tokens[i]

        # Check for unknown operations
        if op_token.replace("-", "").isdigit():
            # Two numbers in a row
            raise ValueError("syntax error")

        # Map back to operation function
        if op_token == "plus":
            op_func = operator.add
        elif op_token == "minus":
            op_func = operator.sub
        elif op_token == "multiplied_by":
            op_func = operator.mul
        elif op_token == "divided_by":
            op_func = operator.truediv
        else:
            raise ValueError("unknown operation")

        # Missing right-hand operand (e.g., "What is 5 plus?")
        if i + 1 >= len(tokens):
            raise ValueError("syntax error")

        # Right operand must be an integer
        try:
            val = int(tokens[i + 1])
        except ValueError:
            raise ValueError("syntax error")

        # Compute strictly left-to-right
        total = int(op_func(total, val))
        i += 2

    return total