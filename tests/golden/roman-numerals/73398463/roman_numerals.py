def roman(number):
    number_dict = {
        1000: "M",
        900: "CM",
        500: "D",
        400: "CD",
        100: "C",
        90: "XC",
        50:  "L",
        40: "XL",
        10: "X",
        9: "IX",
        5: "V",
        4: "IV",
        1: "I"
    }

    roman_result = ""
    parts = []

    for value in number_dict.keys():
        num, number = divmod(number, value)
        parts.extend([value] * num)
    for part in parts:
        roman_result = roman_result + number_dict[part]
    return roman_result

