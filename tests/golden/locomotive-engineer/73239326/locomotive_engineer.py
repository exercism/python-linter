"""Functions which helps the locomotive engineer to keep track of the train."""


def get_list_of_wagons(*ids):
    """Return a list of wagons, given an arbitrary amount of wagon numbers.

    Parameters:
        An arbitrary number of wagon numbers, unpacked.

    Returns:
        list: A list of wagon numbers.
    """
    (*list_of_id, ) = *ids, 
    return list_of_id


def fix_list_of_wagons(each_wagons_id, missing_wagons):
    """Fix the list of wagons.

    Parameters:
        each_wagons_id (list[int]): The list of wagons.
        missing_wagons (list[int]): The list of missing wagons.

    Returns:
        list[int]: The corrected list of wagons.
    """
    wrong_wagon_1, wrong_wagon_2, locomotive, *wagons = each_wagons_id
    return [locomotive, *missing_wagons, *wagons, wrong_wagon_1, wrong_wagon_2]


def add_missing_stops(route, **stops):
    """Add missing stops to route dict.

    Parameters:
        route (dict): The dict of routing information.
        (dict): An arbitrary number of stops.

    Returns:
        dict: The updated route dictionary.
    """
    # route.setdefault("stops", [*stops.values()])
    additional_dict = {
        "stops": [*stops.values()]
    }
    return {**route, **additional_dict}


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
    result = zip(*wagons_rows)
    result_list = []

    for item in result:
        result_list.append([*item])

    return result_list
