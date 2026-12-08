"""
doc
"""
import re

def count_words(sentence):
    """
    doc
    """
    pattern = "([a-zA-Z0-9']*)[\W?|,]*"
    search = re.compile(pattern, re.IGNORECASE)

    result = {}
    for item in search.findall(sentence.strip('\'"')):
        uper = item.strip('\'"').lower()
        if len(uper) > 0:
            if uper in result:
                result[uper] += 1
            else:
                result[uper] = 1

    return result
