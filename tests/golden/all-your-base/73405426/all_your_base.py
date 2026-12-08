def rebase(input_base, digits, output_base):
    #errors
    if input_base < 2:
        raise ValueError("input base must be >= 2")
    if not all([True if 0 <= i < input_base else False for i in digits]):
        raise ValueError("all digits must satisfy 0 <= d < input base")
    if output_base < 2:
        raise ValueError("output base must be >= 2")

    #input base to base 10
    base_10 = sum([digit*(input_base**(len(digits)-i-1)) for i, digit in enumerate(digits)])

    #base 10 to output base
    output_digit_list = list()
    while True:
        output_digit_list.append(base_10 % output_base)
        base_10 //= output_base
        if base_10 == 0:
            break
    return output_digit_list[::-1]