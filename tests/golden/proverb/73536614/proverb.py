def proverb(*input_data, qualifier):
    if input_data == ():
        return []
    *word, = input_data
    result = []
    for idx in range(0, len(word) -1):
        first = word[idx]
        if word[idx + 1] != None:
            second = word[idx + 1]
        else :
            break
        result.append(f"For want of a {first} the {second} was lost.")
    last, *_, = input_data
    if qualifier:
        result.append(f"And all for the want of a {qualifier} {last}.")
    else :
        result.append(f"And all for the want of a {last}.")
    return result
