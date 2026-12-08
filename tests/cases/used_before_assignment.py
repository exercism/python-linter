# checks: used-before-assignment, possibly-used-before-assignment
"""Names used before they are bound, or bound in only one branch."""


def grade(score):
    if score > 90:
        letter = "A"
    elif score > 80:
        letter = "B"
    return letter  # [possibly-used-before-assignment]


def grade_all_branches(score):
    if score > 90:
        letter = "A"
    else:
        letter = "B"
    return letter


def early_exit(score):
    if score > 90:
        letter = "A"
    else:
        raise ValueError("too low")
    return letter


def counter():
    print(count)  # [used-before-assignment]
    count = 0
    return count


def parse(text):
    try:
        value = int(text)
    except ValueError:
        print(value)  # [used-before-assignment]
        value = 0
    return value


def handler_only(text):
    try:
        int(text)
    except ValueError as error:
        message = str(error)
    return message  # [used-before-assignment]


if False:
    DEBUG = True
print(DEBUG)  # [used-before-assignment]


def check_rows(matrix):
    """Pylint treats two tests it can't infer, such as len() of a parameter, as the same test."""
    if len(matrix) > 0:
        row_len = len(matrix[0])
    for row in matrix:
        if len(row) != row_len:
            raise ValueError("irregular")


def check_first(matrix):
    """A test Pylint can infer to an unknown value is a different test."""
    if matrix:
        row_len = len(matrix[0])
    for row in matrix:
        print(row, row_len)  # [possibly-used-before-assignment]


def middle_card(hand):
    """A name bound to a failed inference is unknown, so its test differs from the other test."""
    average = sum(hand) / len(hand)
    size = len(hand)
    if size % 2 == 1:
        mid = size // 2
    return hand[mid] == average  # [possibly-used-before-assignment]


def check_pairs(matrix):
    """len() of a loop variable over a parameter also fails."""
    if len(matrix) > 0:
        row_len = len(matrix[0])
    for _, row in enumerate(matrix):
        if len(row) != row_len:
            raise ValueError("irregular")
