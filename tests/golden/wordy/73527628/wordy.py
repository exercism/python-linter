def answer(question):
    """Parse and evaluate simple math word problems returning the answer as an integer."""
    op_table = {"+" : "plus", "-" : "minus", "*" : "multiplied by", "/" : "divided by"}
    
    for index, item in op_table.items():
        """replace the operations strings for their symbols"""
        question = question.replace(item,index)

    question = question.removeprefix("What is")
    question = question.removesuffix("?")
    question = question.split()
    
    if all(ops not in op_table for ops in question) and len(question) > 1:
        """Checks if it's an unvalid operator"""
        raise ValueError("unknown operation")
    
    try:
        temp = int(question[0])
        for op in range(1,len(question), 2):
            """make the operation"""
            match question[op]:
                case "+": 
                    temp = temp + int(question[op + 1])
                case "-":
                    temp = temp - int(question[op + 1])
                case "*":
                    temp = temp * int(question[op + 1])
                case "/":
                    temp = temp / int(question[op + 1])
                case _:
                    raise ValueError("syntax error")

    except (ValueError, IndexError):
        raise ValueError("syntax error")

    return int(temp)