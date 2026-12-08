def is_valid(isbn):
    """Checks if an ISBN is valid or not."""

    isbn = isbn.replace("-", "")

    if len(isbn) != 10:
        return False

    if not isbn[:9].isdigit():
        return False

    if not (isbn[-1].isdigit() or isbn[-1] == "X"):
        return False

    int_isbn = list(map(int, isbn[:-1]))

    int_isbn.append(10 if isbn[-1] == "X" else int(isbn[-1]))

    stair = list(range(10, 0, -1))

    is_valid = sum(a * b for a, b in zip(int_isbn, stair)) % 11 == 0

    return is_valid

