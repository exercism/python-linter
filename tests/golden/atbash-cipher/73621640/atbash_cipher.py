
def encode(plain_text):
    result = []
    for char in plain_text.lower():
        if char.isalpha():
            result.append(chr(219 - ord(char)))
        elif char.isdigit():
            result.append(char)
    text = "".join(result)
    group = " ".join(text[i:i+5] for i in range(0, len(text), 5))
    return group



def decode(ciphered_text):
    result = []
    ciphered_text = ciphered_text.replace(" ","")
    for char in ciphered_text:
        if char.isalpha():
            result.append(chr(219 - ord(char)))
        elif char.isdigit():
            result.append(char)
    text = "".join(result)
    return text

