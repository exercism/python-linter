def rebase(input_base, digits, output_base):
    if not input_base >= 2:
        raise ValueError("input base must be >= 2")
    if not all(0 <= d < input_base for d in digits):
        raise ValueError("all digits must satisfy 0 <= d < input base")  
    if not output_base >= 2:
        raise ValueError("output base must be >= 2") 
    y = []
    x = len(digits) - 1
    for d in digits:
            y.append(d * (input_base ** x))
            x -= 1
    z = sum(y)
    a = []
    while z > 0:
        a.append(z % output_base)
        z = z // output_base
    a.reverse()
    if a == []:
        a = [0]
    return a
    
    