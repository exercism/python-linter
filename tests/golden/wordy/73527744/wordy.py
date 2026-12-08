from operator import add, sub, mul
from operator import floordiv as div

signs = {
    "multiplied" : mul,
    "divided" : div,
    "minus" : sub,
    "plus" : add,
}

def answer(question):
    if (not question.startswith("What is")) or ("cubed" in question):
        raise ValueError("unknown operation")
    
    question = question.removeprefix("What is").removesuffix("?").strip()
    
    if (question.startswith("-") and question[1:].isdigit()) or question.isdigit():
        return int(question)

    if not question:
        raise ValueError("syntax error")

    clean = [word for word in question.split() if word != "by"]
    
    while len(clean) != 1:
        try:
            value_1, operation, value_2, *rest = clean
            clean = [signs[operation](int(value_1), int(value_2)), *rest]
        except:
            raise ValueError("syntax error")            
    
    return int(clean.pop())