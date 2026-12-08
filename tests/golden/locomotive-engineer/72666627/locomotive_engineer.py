"""Functions which helps the locomotive engineer to keep track of the train."""


def get_list_of_wagons(*args):
        *args, = args
        return args


def fix_list_of_wagons(each_wagons_id, missing_wagons):
    a,b, *each_wagons_id = each_wagons_id
    each_wagons_id.append(a)
    each_wagons_id.append(b)
    beginning = []
    for wagon_id in each_wagons_id :
        a, *each_wagons_id = each_wagons_id
        beginning.append(a)
        if wagon_id == 1:
            break
        
    *complete_wagons_id, = *beginning, *missing_wagons, *each_wagons_id
    return complete_wagons_id
            


def add_missing_stops(route, **kwargs):
    *new_routes, = kwargs.values()
    route["stops"] = new_routes
    return route
        
    


def extend_route_information(route, more_route_information):
    complete_route_information = {**route, **more_route_information}
    return complete_route_information


def fix_wagon_depot(wagons_rows):
    wagons = []
    for rows in wagons_rows:
        wagons += *rows,
    fixed_wagons_rows = []
    for index, value in enumerate(wagons):
        if index <= len(wagons)// 3 -1:
            rows = [value, wagons[index+3], wagons[index+ 6]]
            fixed_wagons_rows.append(rows)
    return fixed_wagons_rows
    
            
