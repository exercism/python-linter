def encode(plain_text):
    plain = 'abcdefghijklmnopqrstuvwxyz'
    cipher = 'zyxwvutsrqponmlkjihgfedcba'
    encoded_text = ""
    for char in plain_text:
        if char.isalpha() == True:
            idx_in_plain = plain.find(char.lower())
            encoded_text += cipher[idx_in_plain]
        elif char.isnumeric() == True:
            encoded_text += char.lower()
    final_encoded_text = ''
    final_idx = 0
    for char in encoded_text:
        final_encoded_text += char
        if final_idx % 5 == 4 and final_idx < len(encoded_text) - 1:
            final_encoded_text += ' '
        final_idx += 1
    return final_encoded_text


def decode(ciphered_text):
    plain = 'abcdefghijklmnopqrstuvwxyz'
    cipher = 'zyxwvutsrqponmlkjihgfedcba'
    decoded_text = ""
    for char in ciphered_text:
        if char.isalpha() == True:
            idx_in_cipher = cipher.find(char.lower())
            decoded_text += plain[idx_in_cipher]
        elif char.isnumeric() == True:
            decoded_text += char.lower()
    return decoded_text
