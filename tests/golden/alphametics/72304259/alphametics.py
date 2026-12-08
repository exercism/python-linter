import itertools
import re

def solve(puzzle):
    # Find all uppercase words in the puzzle equation
    words = re.findall(r'[A-Z]+', puzzle.upper())
    if not words:
        return None

    # Unique letters in the equation
    chars = list(set(''.join(words)))
    if len(chars) > 10:
        return None

    # First letters of words cannot be zero (if word length > 1)
    leading_chars = set(word[0] for word in words if len(word) > 1)

    # Split into left side (addends) and right side (result)
    parts = puzzle.upper().split('==')
    if len(parts) != 2:
        parts = puzzle.upper().split('=')
    
    lhs_words = re.findall(r'[A-Z]+', parts[0])
    rhs_word = re.findall(r'[A-Z]+', parts[1])[0]

    # Try all digit permutations
    for perm in itertools.permutations(range(10), len(chars)):
        mapping = dict(zip(chars, perm))

        # Enforce leading zero rule
        if any(mapping[char] == 0 for char in leading_chars):
            continue

        # Convert words to numerical sums
        def word_to_val(word):
            return int(''.join(str(mapping[c]) for c in word))

        if sum(word_to_val(w) for w in lhs_words) == word_to_val(rhs_word):
            return mapping

    return None
