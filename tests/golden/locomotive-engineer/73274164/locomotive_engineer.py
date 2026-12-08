"""Functions which helps the locomotive engineer to keep track of the train."""


def get_list_of_wagons(*numbers):
    """Return a list of wagons, given an arbitrary amount of wagon numbers.

    Parameters:
        An arbitrary number of wagon numbers, unpacked.

    Returns:
        list: A list of wagon numbers.
    """
    return list(numbers)


def fix_list_of_wagons(each_wagons_id, missing_wagons):
    """Fix the list of wagons.

    Parameters:
        each_wagons_id (list[int]): The list of wagons.
        missing_wagons (list[int]): The list of missing wagons.

    Returns:
        list[int]: The corrected list of wagons.
    """
    first_wagon, second_wagon, third_wagon, *rest_wagons = each_wagons_id
    return [third_wagon] + missing_wagons + rest_wagons + [first_wagon] + [second_wagon]


def add_missing_stops(route, **stops):
    """Add missing stops to route dict.

    Parameters:
        route (dict): The dict of routing information.
        (dict): An arbitrary number of stops.

    Returns:
        dict: The updated route dictionary.
    """
    stops_list = []
    [stops_list.append(stop_name) for stop_name in stops.values()]
    route['stops'] = stops_list
    return route
    

def extend_route_information(route, more_route_information):
    """Extend route information with more_route_information.

    Parameters:
        route (dict): The route information.
        more_route_information (dict): The extra route information.

    Returns:
        dict: The extended route information.
    """
    route |= more_route_information
    return route


def fix_wagon_depot(wagons_rows):
    """Fix the list of rows of wagons.

    Parameters:
        wagons_rows (list[list[tuple]]): The list of rows of wagons.

    Returns:
        list[list[tuple]]: the list of rows of wagons.
    """
    result = []
    fixed_wagons_rows = zip(*wagons_rows)
    [result.append(list(fixed_wagons_row)) for fixed_wagons_row in fixed_wagons_rows]
    return result
