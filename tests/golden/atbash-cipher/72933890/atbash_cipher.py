alphabet = "abcdefghijklmnopqrstuvwxyz"
cipher = "zyxwvutsrqponmlkjihgfedcba"

def encode(plain_text):
    indexer = []
    stripped_text = plain_text.strip(" ")

    for letter in stripped_text.lower():
        if letter in alphabet:
            finder = alphabet.find(letter)
            indexer.append(finder)
        elif letter.isdigit():
            indexer.append(letter)
        else:
            continue
    cipher_text = ""
    for index in indexer:
        if isinstance(index, int):
            cipher_text += cipher[index]
        elif isinstance(index, str):
            cipher_text += index

    length = len(cipher_text)
    cipher_list = list(cipher_text)

    spacer = length // 5

    multiplicator = 1
    index = 0

    if spacer == 1:
        cipher_list.insert(5, " ")
    elif spacer > 1:
        while multiplicator < spacer + 1:
            cipher_list.insert(multiplicator * 5 + index, " ")
            multiplicator += 1
            index += 1

    new_cipher = ""

    for new_letter in cipher_list:
        new_cipher += new_letter

    return new_cipher.strip()

def decode(cipher_text):
    stripped_cipher = cipher_text.replace(" ", "")
    indexer = []

    for letter in stripped_cipher:
        if letter in cipher:
            finder = cipher.find(letter)
            indexer.append(finder)
        elif letter.isdigit():
            indexer.append(letter)

    plain_text = ""

    for index in indexer:
        if isinstance(index, int):
            plain_text += alphabet[index]
        elif isinstance(index, str):
            plain_text += index
    return plain_text