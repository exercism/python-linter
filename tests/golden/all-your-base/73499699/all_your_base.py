def to_b10(in_base: int, digits: list[int]) -> int:
    return sum(list(map(lambda d: d[1] * (in_base ** d[0]) , enumerate(digits[::-1]))))

def b10_to(number: int, out_base: int) -> list[int]:
    if number == 0:
        return [0]
    out = []
    while number > 0:
        out.append(number % out_base)
        number = number // out_base
    return out[::-1]

def rebase(input_base, digits, output_base):
    if input_base < 2:
        raise ValueError('input base must be >= 2')
    if output_base < 2:
        raise ValueError('output base must be >= 2')
    if len(digits) == 0:
        return [0]
    if len(digits) == 1 and digits[0] < 3:
        return digits
    if max(digits) >= input_base or min(digits) < 0:
        raise ValueError('all digits must satisfy 0 <= d < input base')
    
    b10 = to_b10(input_base, digits)
    out = b10_to(b10, output_base)
   
    return out
