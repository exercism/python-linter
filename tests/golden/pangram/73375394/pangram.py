def is_pangram(sentence):
    lower = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "y", "x", "z"]
    letters = {}
    for letter in lower:
        letters[letter] = False
    for letter in sentence:
        letter = letter.lower()
        if letter in lower:
            letters[letter] = True
    for value in letters.values():
        if value == False:
            return False
    return True

# I knew it had to have it build in, but didn't know what it was.
import string
string.ascii_lowercase
# A string is iterable directly, so you can loop over it directly - no list needed, and no way to drop a letter.

# The idiomatic version skips the dict entirely.
# The question is really "is every letter of the alphabet in the sentence?"
# Which is a subset check, a job for sets:

# return set(string.ascii_lowercase) <=set(sentence.lower())

# <= on sets means "is a subset of": every letter of the alphabet appears among the sentence's characters.
# Spaces and punctuation in sentence don't matter - extra members on the right are fine. 
# Intersection (a & b) gives you the element both sets share. Any overlap at all produces a non-empty result.
# Subset (a <= b) asks whether every element of a is in b.

# Or, reading closer to the English:
# return all(letter in sentence.lower() for letter in string.ascii_lowercase
# I was reading this backwards, for the letter in string.ascii(lowercase) return if it is sentence.lower(), if all() are True produce True else return False.

# Read it from the for: for each letter in string.ascii_lowercase, produce True/False for
# whether that letter is in sentence.lower(). all() returns True only if every one is True.
# The first `in` is a membership test; the `in` after `for` is what's being looped over.