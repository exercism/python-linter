def rotate(text, key):
    alphabet = {
        0: "A",
        1: "B",
        2: "C",
        3: "D",
        4: "E",
        5: "F",
        6: "G",
        7: "H",
        8: "I",
        9: "J",
        10: "K",
        11: "L",
        12: "M",
        13: "N",
        14: "O",
        15: "P",
        16: "Q",
        17: "R",
        18: "S",
        19: "T",
        20: "U",
        21: "V",
        22: "W",
        23: "X",
        24: "Y",
        25: "Z"
                }
    reversed_alphabet = {letter: number for number, letter in alphabet.items()}
    new_text =[]
    for alpha in text:
        try:
            alpha_num = int(reversed_alphabet[(alpha.upper())])
            if alpha_num + key > 25:
                if alpha.isupper() == True:
                    #text = text.replace((alpha), (alphabet[alpha_num + key -26]))
                    new_text.append((alphabet[alpha_num + key - 26]))
                else:
                    new_text.append((alphabet[alpha_num + key - 26]).lower())
            else:
                if alpha.isupper() == True:
                    new_text.append((alphabet[alpha_num + key]))
                else:
                    new_text.append((alphabet[alpha_num + key]).lower())
        except:
            new_text.append(alpha)
            pass
    return ("".join(new_text))



    