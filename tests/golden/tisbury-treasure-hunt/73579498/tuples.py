"""Functions to help Azara and Rui locate pirate treasure."""

locations_list = ('Seaside Cottages',("1", "C"), 'Blue',
'Aqua Lagoon (Island of Mystery)', 	("1", "F"), 	'Yellow',
'Deserted Docks', 	("2", "A"), 	'Blue'
,'Spiky Rocks', 	("3", "D"), 	'Yellow'
,'Abandoned Lighthouse', 	("4", "B") 	,'Blue',
'Hidden Spring (Island of Mystery)' 	,("4", "E") 	,'Yellow',
'Stormy Breakwater' 	,("5", "B") ,	'Purple',
'Old Schooner' ,	("6", "A") 	,'Purple'
,'Tangled Seaweed Patch', 	("6", "D") 	,'Orange'
,'Quiet Inlet (Island of Mystery)', 	("7", "E") 	,'Orange',
'Windswept Hilltop (Island of Mystery)', 	("7", "F") 	,'Orange',
'Harbor Managers Office', 	("8", "A") 	,'Purple',
'Foggy Seacave', 	("8", "C") 	,'Purple'
)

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
    cords = []
    for i in coordinate: cords.append(i)
    return tuple(cords)

    


def compare_records(azara_record, rui_record):
    """Compare two record types and determine if their coordinates match.

    Parameters:
        azara_record (tuple): A (treasure, coordinate) pair.
        rui_record (tuple): A (location, tuple(coordinate_1, coordinate_2), quadrant) trio.

    Returns:
        bool: Do the coordinates match?
    """
    if azara_record[1] == "".join(rui_record[1]):
        return True
    else:
        return False

    


def create_record(azara_record, rui_record):
    """Combine the two record types (if possible) and create a combined record group.

    Parameters:
        azara_record (tuple): A (treasure, coordinate) pair.
        rui_record (tuple): A (location, coordinate, quadrant) trio.

    Returns:
        tuple or str: The combined record (if compatible), or the string "not a match" (if incompatible).
    """
    if compare_records(azara_record, rui_record):
        return tuple(azara_record + rui_record)
    else:
        return "not a match"

    


def clean_up(combined_record_group):
    """Clean up a combined record group into a multi-line string of single records.

    Parameters:
        combined_record_group (tuple): Everything from both participants.

    Returns:
        str: Everything "cleaned", excess coordinates and information are removed.

    Note:
        The return statement is a multi-lined string with items separated by newlines.
        (see HINTS.md for an example).

    """
    report = ""
    for tup in combined_record_group:
        temp_list = list(tup)
        temp_list.pop(1)
        tup2 = tuple(temp_list)
        report += f"{tup2}\n"
    

    return report
