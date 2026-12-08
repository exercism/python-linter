def rotate(text, key):
    if key > 26:
        raise ValueError("The cipher key must be between 0 and 26.")
    import string
    # import at the top, not inside of the function.
    # Imports inside work, but they run on every call and hide the file's dependencies.
    letters = string.ascii_lowercase
    letters2 = string.ascii_uppercase
    letters_dictionary = {letter : position for position, letter in enumerate(letters)}
    # You need the comma, its what tells Python there are two names to unpack into.
    # cypher_dictionary = {letter : letters[key] for letter in letters if key <26}
    cypher_dictionary = {}
    for letter in letters:
        if letters_dictionary[letter] + key <26:
            cypher_dictionary[letter] = letters_dictionary[letter] + key
        if letters_dictionary[letter] + key >= 26:
            cypher_dictionary[letter] = letters_dictionary[letter] + key - 26
        # Wraparound is what % is for. Your two if's compute "add the key, and if it goes past 25, subtract 26."
        # That's exactly a remainder.
    cypher_dictionary2 = {key.upper() : value for key, value in cypher_dictionary.items()}
    # don't reuse key in the comprehension, even if it works due to the loops local scope. But reading key meaning two different things on adjacent lines is confusing; use letter there.
    cypher_list = []
    for letter in text:
        if letter in cypher_dictionary:
        # if dictionary[key] is a lookup and not a test, if the key exists you get its value; if it doesn't Python raises a KeyError and stops.
        # if dictionary[key] checks whether the value is truthy, not whether the key exists. It still crashes on a missing key.
            cypher_list.append(letters[cypher_dictionary[letter]])
        elif letter in cypher_dictionary2:
            cypher_list.append(letters2[cypher_dictionary2[letter]])
        else:
            cypher_list.append(letter)
        # The else is only attached to the if above it, my text was only lowercase so the else block was always executing; I fixed it by changing it to the if / elif / else structure.
    cypher_text = "".join(cypher_list)
    return cypher_text

rotate("abc, abc", 26)

# shift = key % 26 
# 3 % 26
# Ask : how many whole 26's fit into 3?
# Zero Take out zero 26's and you have 3 leftover so the remainder is 3.
# This keeps the shift between 0 and 25.

# shifted = lower[shift:] + lower[:shift]
# start the alphabet at the shift point, then tack the cut off beginning onto the end.
# That rotated alphabet is the cipher; lining it up against the normal one gives every substitution at once, so no per-letter arithmetic is needed.
# This is called a rotation or shift. "Transposition" in cryptography means rearranging the positions of letters within the message, which is a different kind of cipher.

# table = dict(zip(lower, shifted))
# Pair the plain alphabet with the shifted one using zip, and dict() turns the pairs into a lookup table.

# table.update(zip(upper, upper[shift:] + upper[:shift]))
# Then just update the dictionary applying the same rotation to the uppercase string.

# One table and .get() handles everything else.
# return"".join(table.get(ch, ch) for ch in text)

# It reads in three layers, inside out:
# for ch -> character in text - walk the input string one character at a time.

# The .get() method only reads; it never changed the dict.
# It's two arguments mean different things:
# table.get(key, default)
# what to look up, and then what to return IF that key isn't there.
# So in table.get(key default)
# the first ch is the key to look up, 
# the second ch is the fallback, returned only if ch isn't a key in table.
# This covers spacing and punctuation.

# .join() walks whatever iterable it receives, pulls out each string, and glues them together.
# With a list, it walks the ist; here, it walks a generator expression, pulling each translated character as it is produced.

# The main things to learn / takeaway from my revisions: Your version worked; the refactor just collected several patterns into one place:

# % for wraparound — anything that cycles (alphabets, clock hours, days of the week)
# slice-and-swap to rotate a sequence — seq[k:] + seq[:k]
# dict(zip(keys, values)) — build a lookup table from two parallel sequences
# .get(key, default) — translate if known, otherwise fall back
# a generator fed straight into join — transform each item and glue the results, no accumulator