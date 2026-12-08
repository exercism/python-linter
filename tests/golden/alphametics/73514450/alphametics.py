import re


def solve(puzzle):
    words = re.findall(r"[A-Z]+", puzzle)
    if len(set("".join(words))) > 10:
        return None

    leading = {word[0] for word in words if len(word) > 1}
    addends = [word[::-1] for word in words[:-1]]
    result = words[-1][::-1]
    width = max(map(len, words))
    assignments = {}
    used_digits = set()

    def search(column, row, total):
        if column == width:
            return assignments.copy() if total == 0 else None

        # Assign addend digits from right to left, carrying between columns.
        if row < len(addends):
            word = addends[row]
            if column >= len(word):
                return search(column, row + 1, total)
            letter = word[column]
            if letter in assignments:
                return search(column, row + 1, total + assignments[letter])

            for digit in range(10):
                if digit in used_digits or (digit == 0 and letter in leading):
                    continue
                assignments[letter] = digit
                used_digits.add(digit)
                solution = search(column, row + 1, total + digit)
                if solution is not None:
                    return solution
                del assignments[letter]
                used_digits.remove(digit)
            return None

        # The column sum fixes the result digit, reducing the search space.
        carry, digit = divmod(total, 10)
        if column >= len(result):
            return search(column + 1, 0, carry) if digit == 0 else None
        letter = result[column]
        if letter in assignments:
            if assignments[letter] != digit:
                return None
            return search(column + 1, 0, carry)
        if digit in used_digits or (digit == 0 and letter in leading):
            return None

        assignments[letter] = digit
        used_digits.add(digit)
        solution = search(column + 1, 0, carry)
        del assignments[letter]
        used_digits.remove(digit)
        return solution

    return search(0, 0, 0)
