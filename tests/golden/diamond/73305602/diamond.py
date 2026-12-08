def rows(letter):
    if len(letter) != 1 or letter.upper() not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        raise ValueError("dafuq?")
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    rows = []
    index = alphabet.index(letter)
    single_row = " " * index + "A" + " " * index
    rows.append(single_row)
    multiplier = 1
    for letter in alphabet[1:(index + 1)]:
        rows.append(" " * (index - multiplier) + letter + " " * (2 * multiplier - 1) + letter + " " * (index - multiplier))
        multiplier += 1
    rows += rows[:-1][::-1]
    return rows
