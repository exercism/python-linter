"""Functions to help edit essay homework using string manipulation."""


def capitalize_title(title):
    """Convert the first letter of each word in the title to uppercase if needed.

    Parameters:
        title (str): Essay title that needs title casing.

    Returns:
        str: The title string in title case (first letters capitalized).
    """
    import string 
    return string.capwords(title)
    
def check_sentence_ending(sentence: str) -> bool:

          return sentence.endswith(".")


def clean_up_spacing(sentence):

       return sentence.strip()
        


def replace_word_choice(sentence, old_word, new_word):
    
       return sentence.replace(old_word, new_word)
