
import re
from itertools import permutations


def solve(puzzle):
    # Extract all words from the puzzle
    words = re.findall(r'[A-Z]+', puzzle)

    # Get unique letters
    letters = sorted(set(''.join(words)))

    # More than 10 unique letters cannot be assigned digits
    if len(letters) > 10:
        return None

    # First letter of every multi-letter word cannot be zero
    leading_letters = {
        word[0] for word in words if len(word) > 1
    }

    # Replace words with digit variables in an expression
    equation = puzzle.replace(' ', '').replace('=', '==')

    # Build an expression using a dictionary of digit assignments
    for digits in permutations(range(10), len(letters)):
        mapping = dict(zip(letters, digits))

        # Leading letters cannot be zero
        if any(mapping[letter] == 0 for letter in leading_letters):
            continue

        # Convert each word into its numerical value
        def word_value(match):
            word = match.group()
            return str(
                int(''.join(str(mapping[ch]) for ch in word))
            )

        expression = re.sub(r'[A-Z]+', word_value, equation)

        try:
            if eval(expression):
                return mapping
        except (SyntaxError, ValueError, ZeroDivisionError):
            continue

    return None
