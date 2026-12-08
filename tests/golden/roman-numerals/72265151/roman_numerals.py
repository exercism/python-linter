CHARS = {
    1000: "M",
    500: "D",
    100: "C",
    50: "L",
    10: "X",
    5: "V",
    1: "I",
    4: "IV",
    9: "IX",
    40: "XL",
    90: "XC",
    400: "CD",
    900: "CM",
}


def handle_special(rest, res):
    if rest in CHARS:
        return 0, res + CHARS[rest]
    return rest, res


def hanlde_range(rest, res, max, mid, low, min):
    print(rest, res, min)
    rest, res = handle_special(rest, res)
    if rest == 0:
        return rest, res
    if rest > max:
        res += CHARS[max]
        rest -= max
    elif rest > mid:
        res += CHARS[mid]
        rest -= mid
        if rest // min > 0:
            res += CHARS[min] * (rest // min)
            rest -= min * (rest // min)
    elif rest > low:
        res += CHARS[low]
        rest -= low
    elif rest // min > 0:
        res += CHARS[min] * (rest // min)
        rest -= min * (rest // min)
    return rest, res


def roman(number):
    if number in CHARS:
        return CHARS[number]
    res = ""
    if number // 1000 > 0:
        res += CHARS[1000] * (number // 1000)
    rest = number % 1000
    rest, res = hanlde_range(rest, res, 900, 500, 400, 100)
    rest, res = hanlde_range(rest, res, 90, 50, 40, 10)
    rest, res = hanlde_range(rest, res, 9, 5, 4, 1)
    print(rest, res)
    return res