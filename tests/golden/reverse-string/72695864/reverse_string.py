def reverse(text):
    if not isinstance(text, str):
        return False
    text_list = list(text)
    text_list.reverse()
    reversed_str = ""
    for reverser in text_list:
        reversed_str += reverser
    return reversed_str

print(reverse("Fuck You"))
