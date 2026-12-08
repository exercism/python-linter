"""Functions which helps the locomotive engineer to keep track of the train."""


def get_list_of_wagons(*args):
    new_list = list(args)
    return new_list


def fix_list_of_wagons(each_wagons_id, missing_wagons):
    a,b,*list_3 = each_wagons_id
    pos = list_3.index(1)
    *res, = *list_3[:pos + 1], *missing_wagons, *list_3[pos + 1:], a, b
    return res
    
    


def add_missing_stops(route,**dict_1):
    new_dict = {}
    new_dict["from"] = route["from"]
    new_dict["to"] = route["to"]
    *new_list, = *dict_1.values(),
    new_dict["stops"] = new_list
    return new_dict
    


def extend_route_information(route, more_route_information):
    new_dict = {**route, **more_route_information}
    return new_dict


def fix_wagon_depot(wagons_rows):
    a,b,c = zip(*wagons_rows)
    return [list(a), list(b), list(c)]