"""Solve alphametic puzzles using column-based constraint solving."""


def _parse_puzzle(puzzle: str) -> tuple[list[str], str]:
    """Split a puzzle into its addends and result."""
    left_side, result = puzzle.split("==")
    words = [word.strip() for word in left_side.split("+")]
    result = result.strip()

    return words, result


def _get_letters(words: list[str], result: str) -> set[str]:
    """Return the unique letters used in the puzzle."""
    return {
        character
        for word in [*words, result]
        for character in word
    }


def _get_leading_letters(words: list[str], result: str) -> set[str]:
    """Return letters that cannot be zero."""
    return {
        word[0]
        for word in [*words, result]
        if len(word) > 1
    }


def _reverse_words(words: list[str], result: str) -> tuple[list[str], str]:
    """Reverse the words so their indices represent arithmetic columns."""
    return [word[::-1] for word in words], result[::-1]


def _get_column(
    words: list[str],
    result: str,
    column: int,
) -> tuple[list[str], str | None]:
    """Return the addend letters and result letter for one column."""
    return (
        [word[column] for word in words if len(word) > column],
        result[column] if len(result) > column else None,
    )


def _get_column_count(words: list[str], result: str) -> int:
    """Return the number of columns in the puzzle."""
    return max(max(len(word) for word in words), len(result)) 


def _calculate_column(
    addends: list[int],
    carry: int,
) -> tuple[int, int]:
    """Return the result digit and carry for a column."""
    total = sum(addends) + carry
    result_digit = total % 10
    new_carry = total // 10

    return result_digit, new_carry


def _get_digits(
    letters: list[str],
    assignments: dict[str, int],
) -> list[int] | None:
    """Return assigned digits, or None if a letter is unassigned."""
    digits = []

    for letter in letters:
        if letter not in assignments:
            return None

        digits.append(assignments[letter])

    return digits


def _check_column(
    addends: list[str],
    result: str,
    assignments: dict[str, int],
    carry: int,
) -> tuple[bool, int]:
    """Check a column and return its validity and new carry."""
    addend_digits = _get_digits(addends, assignments)

    if addend_digits is None:
        return False, carry

    result_digits = _get_digits([result], assignments)

    if result_digits is None:
        return False, carry

    calculated_digit, new_carry = _calculate_column(
        addend_digits,
        carry,
    )

    return calculated_digit == result_digits[0], new_carry


def _get_available_digits(assignments: dict[str, int]) -> set[int]:
    """Return digits that have not been assigned."""
    return set(range(10)) - set(assignments.values())


def _get_unassigned(
    letters: list[str],
    assignments: dict[str, int],
) -> list[str]:
    """Return letters that do not yet have assigned digits."""
    return [
        letter
        for letter in letters
        if letter not in assignments
    ]


def _is_valid_assignment(
    letter: str,
    digit: int,
    leading_letters: set[str],
    assignments: dict[str, int],
) -> bool:
    """Return whether a digit can be assigned to a letter."""
    return (
        digit in _get_available_digits(assignments)
        and not (letter in leading_letters and digit == 0)
    )


def _solve_column(
    words: list[str],
    result: str,
    column: int,
    carry: int,
    assignments: dict[str, int],
    leading_letters: set[str],
) -> dict[str, int] | None:
    """Find assignments that satisfy the current and remaining columns."""
    addends, result_letter = _get_column(words, result, column)

    if result_letter is None:
        return None

    column_letters = addends + [result_letter]

    unassigned = _get_unassigned(column_letters, assignments)

    if unassigned:
        letter = unassigned[0]

        for digit in _get_available_digits(assignments):
            if not _is_valid_assignment(
                letter,
                digit,
                leading_letters,
                assignments,
            ):
                continue

            assignments[letter] = digit

            solution = _solve_column(
                words,
                result,
                column,
                carry,
                assignments,
                leading_letters,
            )

            if solution is not None:
                return solution

            del assignments[letter]

        return None

    valid, new_carry = _check_column(
        addends,
        result_letter,
        assignments,
        carry,
    )

    if not valid:
        return None

    column_count = _get_column_count(words, result)

    if column + 1 == column_count:
        return assignments if new_carry == 0 else None

    return _solve_column(
        words,
        result,
        column + 1,
        new_carry,
        assignments,
        leading_letters,
    )


def solve(puzzle: str) -> dict[str, int]:
    """Return a digit assignment that solves the alphametic puzzle."""
    words, result = _parse_puzzle(puzzle)

    letters = list(_get_letters(words, result))
    leading_letters = _get_leading_letters(words, result)

    words, result = _reverse_words(words, result)

    solution = _solve_column(
        words,
        result,
        0,
        0,
        {},
        leading_letters,
    )

    return solution