# checks: undefined-loop-variable, cell-var-from-loop
"""Loop variables used after the loop, and closures that capture a loop variable."""


def last_word(words):
    for word in words:
        print(word)
    return word  # [undefined-loop-variable]


def last_number():
    for number in range(10):
        print(number)
    return number


def last_letter():
    for letter in ["a", "b"]:
        print(letter)
    return letter


def first_match(words):
    for word in words:
        if word:
            break
    else:
        return None
    return word


def callbacks(names):
    handlers = []
    for name in names:
        handlers.append(lambda: print(name))  # [cell-var-from-loop]
    return handlers


def safe_callbacks(names):
    handlers = []
    for name in names:
        handlers.append(lambda name=name: print(name))
    return handlers


def squares():
    return [lambda: value * value for value in range(3)]  # [cell-var-from-loop, cell-var-from-loop]
