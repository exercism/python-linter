def add_prefix_un(word):
    return 'un' + word;


def make_word_groups(vocab_words):
    """Transform a list containing a prefix and words into a ' :: ' separated string."""
    prefix = vocab_words[0]
    prefixed_words = [prefix + word for word in vocab_words[1:]]
    return " :: ".join([prefix, *prefixed_words])


def remove_suffix_ness(word):
    """Remove the 'ness' suffix from word while restoring any 'y' changed to 'i'."""
    root = word[:-4]
    if root.endswith("i"):
        return root[:-1] + "y"
    return root

import string


def adjective_to_verb(sentence, index):
    """Change the adjective within the sentence to a verb."""
    word = sentence.split()[index].rstrip(string.punctuation)
    return word + "en"
