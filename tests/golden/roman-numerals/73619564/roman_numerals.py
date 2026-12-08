VALUES = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100,  "C"), (90,  "XC"), (50,  "L"), (40,  "XL"),
    (10,   "X"), (9,   "IX"), (5,   "V"), (4,   "IV"), (1, "I"),
]

def roman(num):
    if isinstance(num, bool) or not isinstance(num, int):
        raise TypeError(f"需要整数，收到 {type(num).__name__}")
    if not 1 <= num <= 3999:
        raise ValueError(f"超出范围（1..3999）：{num}")

    parts = []
    for value, symbol in VALUES:
        count, num = divmod(num, value)   # 商 = 这个符号用几次，余数继续往下走
        parts.append(symbol * count)
    return "".join(parts)

