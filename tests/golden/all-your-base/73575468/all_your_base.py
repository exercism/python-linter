def rebase(input_base, digits, output_base):
    if input_base < 2:
        raise ValueError("input base must be >= 2")
    if output_base < 2:
        raise ValueError("output base must be >= 2")
    if any(d < 0 or d >= input_base for d in digits):
        raise ValueError("all digits must satisfy 0 <= d < input base")
    def number_to_base_ten(digits):
        base_to_ten = sum(d * (input_base**(len(digits)-index-1)) for index, d in enumerate(digits))
        return [int(d) for d in str(base_to_ten)]
    def number_from_base_ten(digits):
        output_digits = []
        whole_number = int("".join(map(str,digits)))
        if whole_number == 0:
            return [0]
        while whole_number > 0:
            output_digits = output_digits + [whole_number%output_base]
            whole_number = whole_number//output_base
        output_digits.reverse()
        return output_digits
    if output_base == 10:
        return number_to_base_ten(digits)
    if input_base == 10:
        return number_from_base_ten(digits)
    return number_from_base_ten(number_to_base_ten(digits))
        
            
