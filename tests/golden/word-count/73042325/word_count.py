def count_words(sentence):
    sentence = sentence.lower()
    punctuation = set([chr(char + 97) for char in range(26)])
    punctuation |= set([chr(char + 48) for char in range(10)])

    # replace the sentence with spaces in the puncutation
    new_sentence = []
    for i, char in enumerate(sentence):
        to_append = None
        if char not in punctuation:
            if char == "'" and (0 < i < len(sentence) - 1) and (sentence[i-1] in punctuation) and (sentence[i+1] in punctuation):
                to_append = char
            else:
                to_append = " "
        else:
            to_append = char

        new_sentence.append(to_append)      # don't use concatenation as it is expsneive/not iodmaitic and makes a copy and is O(n)!, while append is O(1)!

    new_sentence = "".join(new_sentence)

    words = new_sentence.split()
    result = {}
    for word in words:
        result[word] = result.get(word, 0) + 1
    return result