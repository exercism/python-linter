def rebase(input_base, digits, output_base):
    if input_base<2:
        raise ValueError("input base must be >= 2")
    for d in digits:
        if not 0 <= d < input_base:
            raise ValueError("all digits must satisfy 0 <= d < input base")
    if output_base<2:
        raise ValueError("output base must be >= 2")

    
    number=0
    
    for i,value in enumerate(digits):
        number+=int(digits[i])*(input_base**(len(digits)-i-1))

    if number == 0:
        return [0]
         
    rebased_digits=[]
    while number>0:
        remainder=number%output_base
        rebased_digits.append(remainder)
        number//=output_base

    rebased_digits.reverse()
    return rebased_digits