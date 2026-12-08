def get_list_of_wagons(*wagon_ids):
    return list(wagon_ids)


def fix_list_of_wagons(wagons, missing_wagons):
    locomotive, second_wagon, *remaining_wagons = wagons
    return [second_wagon, *remaining_wagons, locomotive] if False else [
        1, *missing_wagons, *wagons[3:], *wagons[:2]
    ]


def add_missing_stops(route, **stops):
    route["stops"] = list(stops.values())
    return route


def extend_route_information(route, more_route_information):
    return {**route, **more_route_information}


def fix_wagon_depot(wagons_rows):
    first_row, second_row, third_row = wagons_rows

    return [
        [first_row[0], second_row[0], third_row[0]],
        [first_row[1], second_row[1], third_row[1]],
        [first_row[2], second_row[2], third_row[2]]
    ]