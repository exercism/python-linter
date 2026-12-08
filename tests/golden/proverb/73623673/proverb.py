
def proverb(*words, qualifier=None):
    result = []

    for i in range(len(words) - 1):
        line = "For want of a " + words[i] + " the " + words[i + 1] + " was lost."
        result.append(line)

    if words:
        if qualifier:
            last_line = "And all for the want of a " + qualifier + " " + words[0] + "."
        else:
            last_line = "And all for the want of a " + words[0] + "."

        result.append(last_line)

    return result
