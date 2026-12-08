square = lambda number: 2 ** (number-1) if 0 < number < 65 else exec('raise ValueError("square must be between 1 and 64")')

total = lambda: sum(2**x for x in range(64))