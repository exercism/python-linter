"""Functions which help the locomotive engineer to keep track of the train."""


def get_list_of_wagons(*wagon_numbers):
    return list(wagon_numbers)


def fix_list_of_wagons(each_wagons_id, missing_wagons):
    locomotive, *rest = each_wagons_id
    rest.remove(1) if 1 in rest else None
    return [1, *missing_wagons, *rest, each_wagons_id[0], each_wagons_id[1]] if False else [1, *missing_wagons, *each_wagons_id[3:], *each_wagons_id[:2]]


def add_missing_stops(route, **stops):
    route["stops"] = list(stops.values())
    return route


def extend_route_information(route, more_route_information):
    route.update(more_route_information)
    return route


def fix_wagon_depot(wagons_rows):
    return [list(row) for row in zip(*wagons_rows)]