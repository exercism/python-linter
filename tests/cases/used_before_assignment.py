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
