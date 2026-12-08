"""A merry solve alphametic addition puzzles using backtracking module.

Each letter represents a unique decimal digit. Leading letters of
multi-letter numbers cannot be zero.

The solver processes the addition from right to left, assigning digits
one column at a time and propagating carries between columns.
"""


from itertools import permutations


NUMBERS = set(range(10))


def solve(puzzle: str) -> dict[str, int] | None:
    """Return a valid letter-to-digit mapping, or None if unsolvable."""

    str_addends, str_sum = _normalize(puzzle)

    if any(len(addend) > len(str_sum) for addend in str_addends):
        return None

    letters_available = "".join(sorted(set("".join(str_addends) + str_sum)))

    if len(letters_available) > 10:
        raise ValueError("Invalid puzzle")

    solution = _solve(str_addends, str_sum, 0, 0, None)

    if solution is not None:
        return solution

    return None


def _solve(
    addends: tuple[str, ...],
    result: str,
    right_index: int,
    carry: int,
    previous_solution: dict[str, int] | None,
) -> dict[str, int] | None:
    """Search recursively for a valid solution, processing right to left."""

    if previous_solution is None:
        previous_solution = {}

    max_len = len(result)

    if right_index >= max_len:
        return previous_solution if carry == 0 else None

    letters = LetterHelper(addends, result, right_index, previous_solution)

    for permutation in permutations(NUMBERS - set(previous_solution.values()), len(letters.new_letters)):
        solution_for_permutation = dict(zip(letters.new_letters, permutation))
        solution = {**previous_solution, **solution_for_permutation}

        if any(
            letter in letters.leading_letters and digit == 0
            for letter, digit in solution.items()
        ):
            continue # numbers can't start by zero

        digit_sum = sum(
            solution[letter]
            for letter in letters.column_letters
        ) + carry

        if digit_sum % 10 != solution[letters.result_letter]:
            continue

        next_carry = digit_sum // 10

        candidate = _solve(
            addends,
            result,
            right_index + 1,
            next_carry,
            solution,
        )

        if candidate is not None:
            return candidate

    return None


def _normalize(puzzle: str) -> tuple[tuple[str, ...], str]:
    """Split an addition puzzle into its addends and result."""

    addition, result = puzzle.split("==")
    addends = addition.split("+")
    return (
        tuple(addend.strip() for addend in addends),
        result.strip()
    )


class LetterHelper:
    """Collect letter and assignment information for one column."""

    def __init__(self, addends: list[str], result: str, right_index: int, already_assigned_letters: dict[str, int] | None):
        self.right_index = right_index
        self.position = -(right_index + 1)
        self.addends = addends
        self.result = result
        self.already_assigned_letters = already_assigned_letters or {}

        self.result_letter = result[self.position]
        self.leading_letters = self.extract_leading_letters()
        self.column_letters = self.extract_column_letters()
        self.unique_letters = self.extract_unique_letters()
        self.new_letters = self.extract_new_letters()

    def extract_leading_letters(self):
        """Return letters that cannot represent zero."""

        return set(
            word[0]
            for word in (*self.addends, self.result)
            if len(word) > 1
        )

    def extract_column_letters(self):
        """Return addend letters present in the current column."""

        return tuple(
            number[self.position]
            for number in self.addends
            if self.right_index < len(number)
        )

    def extract_unique_letters(self):
        """Return distinct letters involved in the current addition column."""

        return tuple(
            sorted(set(self.column_letters) | {self.result_letter})
        )

    def extract_new_letters(self):
        """Return current-column letters that still need digit mapping."""

        return tuple(
            letter
            for letter in self.unique_letters
            if letter not in self.already_assigned_letters
        )