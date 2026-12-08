from operator import add, sub, mul
from operator import floordiv as div

signs = {
    "multiplied" : mul,
    "divided" : div,
    "minus" : sub,
    "plus" : add,
}

def clean(unclean):
    if (not unclean.startswith("What is")) or ("cubed" in unclean):
        raise ValueError("unknown operation")

    return (unclean.removeprefix("What is")
            .removesuffix("?")
            .replace("by", "")
            .strip()).split()

def calculate(cleaned):
    if len(cleaned) == 1:
        return int(cleaned.pop())
    try:
        value_1, operation, value_2, *rest = cleaned
        cleaned = [signs[operation](int(value_1), int(value_2)), *rest]
    except:
        raise ValueError("syntax error")
    return calculate(cleaned)

def answer(question):
    return calculate(clean(question))