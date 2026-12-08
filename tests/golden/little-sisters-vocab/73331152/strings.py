"""Functions for creating, transforming, and adding prefixes to strings."""

def add_prefix_un(word):
    prefax = "un" + word
    return prefax


def make_word_groups(vocab_words):
    vocab_words = f' {vocab_words[0]}'.join(vocab_words)
    vocab_words = vocab_words.split(' ')
    vocab_words = ' :: '.join(vocab_words)
    return vocab_words
        


def remove_suffix_ness(word):
    word = list(word)
    del word[-4:]
    if word[-1] == 'i':
        del word[-1]
        word.append('y')
        word = ''.join(word)
    else:
        word = ''.join(word)
    return word
    



def adjective_to_verb(sentence, index):
    from string import punctuation
    x = []
    lerst = sentence.split(' ')
    word = lerst[index]
    word = list(word)
    for i in word:
        if i not in punctuation:
            x.append(i)
    word = ''.join(x)
    word = word + 'en'
    return word