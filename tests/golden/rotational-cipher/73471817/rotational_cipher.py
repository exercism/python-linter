def rotate(text, key):
    import string

    answer = ""

    letter_low = string.ascii_lowercase
    letter_up = string.ascii_uppercase
    for i in text:
        if i in letter_low:
            change = (letter_low.index(i) + key) % 26
            i = letter_low[change]

        if i in letter_up:
            change = (letter_up.index(i) + key) % 26
            i = letter_up[change]

        answer += i

    return answer
