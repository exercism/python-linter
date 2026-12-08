VOWELS = {"a", "e", "i", "o", "u"}


def count_consonants(word: str) -> int:
    count = 0
    for letter in word:
        if letter not in VOWELS:
            count += 1

        if letter in VOWELS:
            break
    return count


def consonants_sequence(word: str) -> bool:
    for letter in word:
        if letter in VOWELS:
            return False
    return True


def first_rule(word: str) -> str:
    if word[0] in VOWELS or (word.find("xr") == 0 or word.find("yt") == 0):
        return word + "ay"
    return word


def second_rule(word: str) -> str:
    consonants = word[0 : count_consonants(word)]

    if word[0 : count_consonants(word) + 1].endswith("qu") or (
        word.find("y") > 0 and consonants_sequence(word[0 : word.find("y")])
    ):
        return word

    return word.replace(consonants, "") + (consonants + "ay")


def third_rule(word: str) -> str:
    location_rule = word.find("qu")

    if not consonants_sequence(word[0:location_rule]):
        return word

    if location_rule == -1:
        return word

    if location_rule == 0:
        return word.replace("qu", "") + "qu" + "ay"

    consonants = word[0 : count_consonants(word[0:location_rule])]

    return word.replace(consonants + "qu", "") + consonants + "qu" + "ay"


def four_rule(word: str) -> str:
    location_rule = word.find("y")

    if location_rule == -1:
        return word

    consonants = word[0 : count_consonants(word[0:location_rule])]

    if not consonants_sequence(consonants):
        return word

    return word.replace(consonants, "") + consonants + "ay"


def translate(text):
    words = str(text).split(" ")
    new_words = []

    for word in words:
        for rule in [first_rule, second_rule, third_rule, four_rule]:
            translated = rule(word)
            if translated != word:
                new_words.append(translated)
                break
        else:
            new_words.append(word)

    return " ".join(new_words)