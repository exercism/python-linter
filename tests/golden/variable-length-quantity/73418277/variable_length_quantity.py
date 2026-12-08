def encode(numbers: list[str]) -> list[int]:
    output = list()
    for i in numbers:
        digit = list()
        while i:
            digit.append(int(i % 0x80 + 0b10000000 if digit else i % 0x80))
            i //= 0x80
        output.extend(digit[::-1]) if digit else output.extend([0]) 
    return output

def decode(bytes_: list[str]) -> list[str]:
    def singular_decode(byte_: list[str]) -> list[str]:
        output = 0
        output_list = []
        for single_byte in byte_:
            output = output * 128 + single_byte % 0b10000000
        return output_list if output_list else [output] 

    terminal_digits = [i//128 != 1 for i in bytes_]
    if not terminal_digits[-1]:
        raise ValueError("incomplete sequence")

    sliding_mask = []
    grouped_bytes = []
    for val, mask in zip(bytes_, terminal_digits):
        sliding_mask.append(val)
        if mask:
            grouped_bytes.append(sliding_mask)
            sliding_mask = []

    if sliding_mask:
        grouped_bytes.append(sliding_mask)

    print(terminal_digits)
    
    return [out for outs in [singular_decode(i) for i in grouped_bytes] for out in outs]
    #print(terminal_digits)
    