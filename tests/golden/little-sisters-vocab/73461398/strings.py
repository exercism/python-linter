def add_prefix_un(word):
    return "un" + word 

def make_word_groups(vocab_words):
    prefix = vocab_words[0]
    vocab_words.pop(0)
    word_groups = list()
    word_groups.append(prefix)
    for word in vocab_words: 
        new_word = prefix + word
        word_groups.append(new_word) 
    return ' :: '.join(word_groups)

def remove_suffix_ness(word):
    without_ness = word[:len(word) - 4]
    if without_ness[-1] == "i":
        without_ness_list = list(without_ness)
        without_ness_list[-1] = "y"
        without_ness = "".join(without_ness_list)
    return without_ness

def adjective_to_verb(sentence, index):
    sentence_split = sentence.split()
    word = sentence_split[index]
    if "." in word or "," in word:
        word = word[:len(word) - 1]
    return word + "en"