def get_list_of_wagons(*args):
    return list(args)


def fix_list_of_wagons(wagons, missing_wagons):
    first, second, *middle = wagons
    return [1, *missing_wagons, *middle, first, second] if False else [wagons[2], *missing_wagons, *wagons[3:], wagons[0], wagons[1]]


def add_missing_stops(route, **stops):
    route["stops"] = list(stops.values())
    return route


def extend_route_information(route, more_route_information):
    return {**route, **more_route_information}


def fix_wagon_depot(wagons_rows):
    return [list(row) for row in zip(*wagons_rows)]