OPERATORS = "plus", "minus", "multiplied", "divided"

def answer(question):
    
    if not question.startswith("What is") or not question.endswith("?"):
        raise ValueError("syntax error")
    
    # "What is 6 multiplied by 4?"  ==> 6 multiplied by 4
    question_stripped = question.removeprefix("What is").removesuffix("?").strip()

    if not len(question_stripped):
        raise ValueError("syntax error")
        
    if question_stripped.lstrip("-").isnumeric():
        return int(question_stripped)
    
    if not any(operator in question_stripped for operator in OPERATORS):
        raise ValueError("unknown operation")
        
    # 6 multiplied by 4 => 6 multiplied 4    
    question_stripped = question_stripped.replace("by ", "")
    chunks = question_stripped.split(" ")
    
    try:
        # first run
        result = apply_operation(chunks[0], chunks[1], chunks[2])
        
        # subsequent runs
        for index in range(3, len(chunks), 2):
            result = apply_operation(result, chunks[index], chunks[index + 1])
        return result
    except:
        raise ValueError("syntax error")


def apply_operation(number_one, operator, number_two):
    if operator == "plus":
        return int(number_one) + int(number_two)
    
    if operator == "minus":
        return int(number_one) - int(number_two)
    
    if operator == "multiplied":
        return int(number_one) * int(number_two)
    
    if operator == "divided":
        return int(number_one) / int(number_two)
    
    raise ValueError("unknown operation")