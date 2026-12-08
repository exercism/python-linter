OPERATIONS = {
    "plus": lambda val1, val2: val1 + val2,
    "minus": lambda val1, val2: val1 - val2,
    "multiplied by": lambda val1, val2: val1 * val2,
    "divided by": lambda val1, val2: val1 / val2
}


def solve(val1, operation, val2) -> int | float:
    try:
        return OPERATIONS[operation](val1, val2)
    except (KeyError, TypeError):
        raise ValueError("syntax error")


def answer(question: str) -> int:
    question_stack = question[:-1].split()[::-1]
    answer_stack: list = []

    if " ".join(question_stack.pop() for _ in range(2)) + question[-1] != "What is?":
        raise ValueError("syntax error")

    while question_stack:
        string = question_stack.pop()
        if string in {"multiplied", "divided"}:
            string += " " + question_stack.pop()

        try:
            string = int(string)
        except ValueError:
            if string not in OPERATIONS.keys():
                raise ValueError("unknown operation")

        answer_stack.append(string)
        if len(answer_stack) == 3:
            answer_stack = [solve(*answer_stack)]

    if len(answer_stack) != 1:
        raise ValueError("syntax error")
    return answer_stack[0]
