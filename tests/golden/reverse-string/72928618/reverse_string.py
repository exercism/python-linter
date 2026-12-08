def reverse_v2(text: str):
    reversed = "".join([l for l in text].__reversed__()) if text else ""
    return reversed


def reverse(text: str):
    return text[::-1]