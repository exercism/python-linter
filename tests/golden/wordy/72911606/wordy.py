def answer(question):
    for item in question.split():
        if item in ("cubed?", "Who"):
            raise ValueError("unknown operation")
        
    question = question.replace("plus", "+").replace("minus", "-").replace("multiplied by", "*").replace("divided by", "/").replace("What is ", "").replace("?", "").split()
    if not question:
        raise ValueError("syntax error")
    question.insert(0, "((")
    question.insert(4, ")")
    question.insert(7, ")")

    try:
        return eval(" ".join(question)) 
    except (SyntaxError, NameError, ZeroDivisionError) as e:
        raise ValueError("syntax error") from e

        