OPERATORS = {
    "plus": "+",
    "minus": "-",
    "multiplied": "*",
    "divided": "/"
}


def clean_question(question):
    question = question.lower().replace("what is", "").replace("?", "").replace("by", "")

    if not question:
        raise ValueError("syntax error")

    return question


def convert_math_operation(question):
    math_operation = []
    question = question.split()

    for index, op_num in enumerate(question):
        operators = OPERATORS.keys()

        if (index + 1) % 2 == 0 and not op_num in operators:
            if op_num.isalpha():
                raise ValueError("unknown operation")

            raise ValueError("syntax error")

        math_operation.append(OPERATORS.get(op_num, op_num))

    if math_operation[-1] in OPERATORS.values():
        raise ValueError("syntax error")

    return math_operation


def answer(question):
    question = clean_question(question)
    math_operation = convert_math_operation(question)

    if len(math_operation) == 1:
        return int(math_operation[0])

    while math_operation and len(math_operation) >= 3:
        left_operand = math_operation[0]
        operator = math_operation[1]
        right_operand = math_operation[2]

        total = eval(f"{left_operand} {operator} {right_operand}")
        math_operation = math_operation[3:]
        math_operation.insert(0, total)

    return int(math_operation[0])
