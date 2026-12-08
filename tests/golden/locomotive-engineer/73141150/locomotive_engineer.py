"""Functions which helps the locomotive engineer to keep track of the train."""


def get_list_of_wagons(*num):
    """Return a list of wagons, given an arbitrary amount of wagon numbers.

    Parameters:
        An arbitrary number of wagon numbers, unpacked.

    Returns:
        list: A list of wagon numbers.
    """
    *list, = *num,
    return list

def fix_list_of_wagons(each_wagons_id, missing_wagons):
    """Fix the list of wagons.

    Parameters:
        each_wagons_id (list[int]): The list of wagons.
        missing_wagons (list[int]): The list of missing wagons.

    Returns:
        list[int]: The corrected list of wagons.
    """
    var = each_wagons_id.pop(0)
    var2 = each_wagons_id.pop(0)
    each_wagons_id.append(var)
    each_wagons_id.append(var2)
    first, *last, = *each_wagons_id,
    *new_each_wagons_id, = first, *missing_wagons, *last,
    return new_each_wagons_id


def add_missing_stops(route, **stops):
    """Add missing stops to route dict.

    Parameters:
        route (dict): The dict of routing information.
        (dict): An arbitrary number of stops.

    Returns:
        dict: The updated route dictionary.
    """
    *list_stop, = stops.values()
    dic = {}
    dic['stops'] = list_stop
    final_dict = {**route, **dic}
    return final_dict


def extend_route_information(route, more_route_information):
    """Extend route information with more_route_information.

    Parameters:
        route (dict): The route information.
        more_route_information (dict): The extra route information.

    Returns:
        dict: The extended route information.
    """
    final = {**route, **more_route_information}
    return final


def fix_wagon_depot(wagons_rows):
    """Fix the list of rows of wagons.

    Parameters:
        wagons_rows (list[list[tuple]]): The list of rows of wagons.

    Returns:
        list[list[tuple]]: the list of rows of wagons.
    """
    wagons_rows[0][1], wagons_rows[1][0] = wagons_rows[1][0], wagons_rows[0][1]
    wagons_rows[0][2], wagons_rows[2][0] = wagons_rows[2][0], wagons_rows[0][2]
    wagons_rows[1][2], wagons_rows[2][1] = wagons_rows[2][1], wagons_rows[1][2]
    return wagons_rows
    
    
