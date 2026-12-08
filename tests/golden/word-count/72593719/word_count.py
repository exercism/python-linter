from collections import Counter

def count_words(sentence):
    import re
    from collections import Counter

    if sentence.endswith('.'):
        sentence = sentence[:-1]
    
    words = re.findall(r"[0-9]+|[a-z]+'?[a-z]+|\ba\b", sentence.lower())
    words.sort()
    print(words)
    words = [item.replace(':','') for item in words]
    output = Counter()

    for item in words:
        output[item] += 1

    return output
