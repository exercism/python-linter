
def count_words(sentence):
    sentence = sentence.lower()

    words = ""
    result = {}

    for char in sentence:
        if char.isalnum() or char == "'":
            words = words + char
        else:
            if words != "":
                words = words.strip("'")

                if words != "":
                    if words in result:
                        result[words] = result[words] + 1
                    else:
                        result[words] = 1

                words = ""

    if words != "":
        words = words.strip("'")

        if words != "":
            if words in result:
                result[words] = result[words] + 1
            else:
                result[words] = 1

    return result

