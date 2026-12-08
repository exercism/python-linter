import string, math
def cipher_text(plain_text):
    plain_text = plain_text.lower()
    new_text = "".join(plain_text.split())
    cleaned_text = new_text.translate(str.maketrans("", "", string.punctuation))
    new_list = []
    columns = math.ceil(math.sqrt(len(cleaned_text)))
    if columns == 0:
        return ""
    else:
        for x in range(0,len(cleaned_text), columns):
            new_list.append(cleaned_text[x:x+columns])

        encoded = []
        for col in range(columns):
            word = ""
            for row in range(len(new_list)):
                if col < len(new_list[row]):
                    word += new_list[row][col]
                else:
                    word += " "
            encoded.append(word)
        return " ".join(encoded)
                    