"""Functions which helps the locomotive engineer to keep track of the train."""


def get_list_of_wagons(*args):
    """Return a list of wagons, given an arbitrary amount of wagon numbers.

    Parameters:
        An arbitrary number of wagon numbers, unpacked.

    Returns:
        list: A list of wagon numbers.
    """

    id_list = []

    for item in args:
        id_list.append(item)

    return id_list

def fix_list_of_wagons(each_wagons_id, missing_wagons):
    """Fix the list of wagons.

    Parameters:
        each_wagons_id (list[int]): The list of wagons.
        missing_wagons (list[int]): The list of missing wagons.

    Returns:
        list[int]: The corrected list of wagons.
    """
    combined_list = each_wagons_id.copy()
    first, second, *rest = combined_list
    *combined_list_2, = *rest, first, second

    #print(each_wagons_id)
    #print(combined_list_2)

    first, *middle, second_last, last = combined_list_2
    *new_combined_list, = first, *missing_wagons, *middle, second_last, last

    return (new_combined_list)
        
def add_missing_stops(route, **kwargs):
    """Add missing stops to route dict.

    Parameters:
        route (dict): The dict of routing information.
        (dict): An arbitrary number of stops.

    Returns:
        dict: The updated route dictionary.
    """
    
    route["stops"] = route
    added_stops =[]

    for item in route:
        if item == "stops":
            for key, value in kwargs.items():
                added_stops.append(kwargs[key])
            
            route[item] = added_stops

    return route

def extend_route_information(route, more_route_information):
    """Extend route information with more_route_information.

    Parameters:
        route (dict): The route information.
        more_route_information (dict): The extra route information.

    Returns:
        dict: The extended route information.
    """
    combined_information = {**route, **more_route_information}

    return combined_information

def fix_wagon_depot(wagons_rows):
    """Fix the list of rows of wagons.

    Parameters:
        wagons_rows (list[list[tuple]]): The list of rows of wagons.

    Returns:
        list[list[tuple]]: the list of rows of wagons.
    """
    liste = [[] for _ in range(3)]

    for item in wagons_rows:
        i = 0
        p = 0
        while i < len(wagons_rows):
            liste[i].append(item[i])
            i += 1
        p += 1

    return liste