def cipher_text(plain_text):
    text = ''.join(char for char in plain_text.lower() if char.isalnum())
    return ' '.join(''.join(chars) for chars in zip(*[text[i: i + col_num].ljust(col_num) for i in range(0, len(text) + 1, col_num) if text[i: i + col_num]])) if (col_num := (len(text)**0.5).__ceil__()) else ''