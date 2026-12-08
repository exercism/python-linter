def add_prefix_un(word):
    return 'un' + word
    
def make_word_groups(vocab_words):
    separator = ' :: '+vocab_words[0]
    return separator.join(vocab_words)
    
def remove_suffix_ness(word):
    new_word = ''
    if word.endswith('ness'):
        if word.endswith('iness'):
            new_word = word[:-5]+'y'
        else:
            new_word = word[:-4]
    else:
        new_word = word
    return new_word
    
def adjective_to_verb(sentence, index):
    noun = sentence.split()[index]
    if noun.endswith('.'):
        noun = noun[:-1]
    else:
        noun = noun
    verb = noun+'en'
    return verb