"""Module for managing the Bracketeer."""
BRACKETS = dict([
    ("[", "]"),
    ("{", "}"),
    ("(", ")")
])

BREVERSED = {right : left for left, right in BRACKETS.items()}

def is_paired(input_string: str) -> bool:
    """Checks whether the brackets in a string are paired."""
    checklist = []

    for element in input_string:
        if element in BRACKETS.keys():
            checklist.append(element)
        elif element in BRACKETS.values():
            if not checklist:
                return False
            
            if checklist[-1] == BREVERSED[element]:
                del checklist[-1]
            else:
                return False
    if len(checklist) != 0:
        return False
    return True