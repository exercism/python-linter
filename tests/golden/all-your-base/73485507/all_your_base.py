def rebase(input_base, digits, output_base):
    if input_base < 2:
        raise ValueError("input base must be >= 2")
    if not all(0 <= d < input_base for d in digits):
        raise ValueError("all digits must satisfy 0 <= d < input base")
    if output_base < 2:
        raise ValueError("output base must be >= 2")
    output = []
    total = 0
    for i in range(len(digits)):
        total += digits[-(i+1)] * input_base ** (i)
    while total > 0:
        output.insert(0 , total % output_base)
        total = total // output_base

    if output == []:
        return [0]
    return output
    

    
