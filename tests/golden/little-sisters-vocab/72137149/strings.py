"""Functions for creating, transforming, and adding prefixes to strings."""


def add_prefix_un(word):
    return "un" + word


def make_word_groups(vocab_words):
    prefix = vocab_words[0]
    result = prefix
    for i in range(len(vocab_words) - 1):
        result = result + " :: " + prefix + vocab_words[i+1]
    return result


def remove_suffix_ness(word):
    if (word[len(word)-4] + word[len(word)-3] + word[len(word)-2] + word[len(word)-1]) == "ness":
        newWord = ""
        if word[len(word)-5] == "i":
            for i in range(len(word)-5):
                newWord = newWord + word[i]
            newWord = newWord + "y"
        else:
            for i in range(len(word)-4):
                newWord = newWord + word[i]
        return newWord
    else:
        return word

def adjective_to_verb(sentence, index):
    words = []
    if True:
        inspectedIndex = 0
        inspectedCharacter = ""
        newWord = ""
        while inspectedIndex < len(sentence):
            inspectedCharacter = sentence[inspectedIndex]
            if not inspectedCharacter == " " and not inspectedCharacter == ".":
                newWord = newWord + inspectedCharacter
            else:
                words.append(newWord)
                newWord = ""
            inspectedIndex += 1
        words.append(newWord)
    if index < 0:
        index -= 1
    word = words.pop(index)
    return word + "en"
        