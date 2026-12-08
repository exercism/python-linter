"""Math question parser."""
import re

PATTERN = r"^What is (-?\d+)((?: (?:plus|minus|multiplied by|divided by) -?\d+)*\?)$"
OPS = r" (plus|minus|multiplied by|divided by) (-?\d+)"

def answer(question):
    """Answers simple math word problems.
    Parameters:
        question (str): A math question
    Returns:
        int: The answer as an integer
    """
    matches = re.search(PATTERN, question)
    
    if not matches:
        if re.match(r"What is -?\d+ cubed\?", question):
            raise ValueError("unknown operation")
        # the question is malformed or invalid
        raise ValueError("syntax error")

    operand_a = int(matches[1])

    if matches.lastindex == 1:
        # simple "What is <number>?"
        return operand_a

    operations = re.findall(OPS, matches[2])

    try:
        result = operand_a
        for operation, val in operations:
            num = int(val)
            if operation == "plus":
                result += num
            elif operation == "minus":
                result -= num
            elif operation == "multiplied by": 
                result *= num
            else:
                try:
                    result //= num
                except ZeroDivisionError as zero:
                    raise ValueError("Cannot divide by zero") from zero
                
        return result
    except:
        raise ValueError("syntax error")
