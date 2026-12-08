"""Functions which helps the locomotive engineer to keep track of the train."""


def get_list_of_wagons(*ids):
    """Return a list of wagons, given an arbitrary amount of wagon numbers.

    Parameters:
        An arbitrary number of wagon numbers, unpacked.

    Returns:
        list: A list of wagon numbers.
    """
    return list(ids)


def fix_list_of_wagons(each_wagons_id, missing_wagons):
    """Fix the list of wagons.

    Parameters:
        each_wagons_id (list[int]): The list of wagons.
        missing_wagons (list[int]): The list of missing wagons.

    Returns:
        list[int]: The corrected list of wagons.
    """
    wag1, wag2, loc, *wags = each_wagons_id
    *wagons, = *[loc], *missing_wagons, *wags, *[wag1], *[wag2]
    return wagons


def add_missing_stops(route, **kwargs):
    """Add missing stops to route dict.

    Parameters:
        route (dict): The dict of routing information.
        (dict): An arbitrary number of stops.

    Returns:
        dict: The updated route dictionary.
    """
    
    route["stops"] = list(kwargs.values())
    return route


def extend_route_information(route, more_route_information):
    """Extend route information with more_route_information.

    Parameters:
        route (dict): The route information.
        more_route_information (dict): The extra route information.

    Returns:
        dict: The extended route information.
    """
    return {**route, **more_route_information}


def fix_wagon_depot(wagons_rows):
    """Fix the list of rows of wagons.

    Parameters:
        wagons_rows (list[list[tuple]]): The list of rows of wagons.

    Returns:
        list[list[tuple]]: the list of rows of wagons.
    """
    red = wagons_rows[0]
    blue = wagons_rows[1]
    orange = wagons_rows[2]

    row0 = [red[0], blue[0], orange[0]]
    row1 = [red[1], blue[1], orange[1]]
    row2 = [red[2], blue[2], orange[2]]

    return [row0, row1, row2]
    return ordered
