"""Functions to help Azara and Rui locate pirate treasure."""


def get_coordinate(record):
    """Return coordinate value from a tuple containing the treasure name, and treasure coordinate.

    Parameters:
        record (tuple): A (treasure, coordinate) pair.

    Returns:
        str: The extracted map coordinate.
    """

    return record[1]


def convert_coordinate(coordinate):
    """Split the given coordinate into tuple containing its individual components.

    Parameters:
        coordinate (str): A string map coordinate.

    Returns:
        tuple: The string coordinate split into its individual components.
    """

    digits = [c for c in coordinate if c >= "0" and c <= "9"]
    alphas = [c for c in coordinate if not (c >= "0" and c <= "9")]
    return "".join(digits), "".join(alphas)


def compare_records(azara_record, rui_record):
    """Compare two record types and determine if their coordinates match.

    Parameters:
        azara_record (tuple): A (treasure, coordinate) pair.
        rui_record (tuple): A (location, tuple(coordinate_1, coordinate_2), quadrant) trio.

    Returns:
        bool: Do the coordinates match?
    """

    cc1 = convert_coordinate(azara_record[1])  # '4B' -> ('4', 'B')
    cc2 = rui_record[1]
    return cc1 == cc2


def create_record(azara_record, rui_record):
    """Combine the two record types (if possible) and create a combined record group.

    Parameters:
        azara_record (tuple): A (treasure, coordinate) pair.
        rui_record (tuple): A (location, coordinate, quadrant) trio.

    Returns:
        tuple or str: The combined record (if compatible), or the string "not a match" (if incompatible).
    """

    if compare_records(azara_record, rui_record):
        return azara_record + rui_record
    return "not a match"


def clean_up(combined_record_group):
    """Clean up a combined record group into a multi-line string of single records.

    Parameters:
        combined_record_group (tuple): Everything from both participants.

    Returns:
        str: Everything "cleaned", excess coordinates and information are removed.

    Note:
        The return statement is a multi-lined string with items separated by newlines.
        (see HINTS.md for an example).

    """

    results = []

    for r in combined_record_group:
        ar = r[:2]
        rr = r[2:]
        treasure, _ = ar
        location, coords, sector = rr
        summary = (treasure, location, coords, sector)
        results.append(f"{summary}")

    return "\n".join(results) + "\n"


def differ(a, b):
    if len(a) != len(b):
        print(f"Different lengths: len(a)={len(a)}, len(b)={len(b)}")
        return False

    result = []
    for i, c in enumerate(a):
        if c == b[i]:
            result.append(c)
        else:
            result.append("?")
    return "".join(result)
