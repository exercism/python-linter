# checks: too-many-branches, too-many-boolean-expressions
"""Functions with many branches, and conditions with many parts."""


def classify(score):  # [too-many-branches]
    """Thirteen branches."""
    if score > 90:
        grade = "A"
    elif score > 80:
        grade = "B"
    elif score > 70:
        grade = "C"
    elif score > 60:
        grade = "D"
    else:
        grade = "F"
    for _ in range(2):
        if grade == "A":
            break
    else:
        grade += "?"
    while grade.endswith("?"):
        grade = grade[:-1]
    if not grade:
        grade = "F"
    if grade == "F":
        grade += "-"
    try:
        bonus = 100 / score
    except ZeroDivisionError:
        bonus = 0
    finally:
        print(bonus)
    return grade


def twelve(score):
    """Twelve branches is the limit."""
    match score:
        case 1 | 2:
            result = "low"
        case 3:
            result = "three"
        case _:
            result = "many"
    if score:
        result += "!"
    else:
        result += "?"
    for _ in range(score):
        result += "."
    try:
        result += str(1 / score)
    except ZeroDivisionError:
        result += "x"
    except ValueError:
        result += "y"
    else:
        result += "z"

    def inner():
        if score:
            return 1
        return 2
    return result + str(inner())


def is_valid(a_value, b_value, c_value, d_value):
    """Six boolean expressions in an if."""
    if a_value and b_value or (c_value and not d_value) or a_value and c_value:  # [too-many-boolean-expressions]
        return True
    if a_value and b_value and c_value and d_value and a_value:
        return False
    return a_value and b_value and c_value and d_value and a_value and b_value
