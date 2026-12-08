def find(search_list, value):
    wei = len(search_list)-1
    list_get = search_list
    while list_get != []:
        if len(list_get) % 2 == 1:
            if list_get[len(list_get) // 2] == value:
                wei -= len(list_get) // 2
                break
            elif list_get[len(list_get) // 2] < value:
                wei = wei
                list_get = list_get[len(list_get) // 2 + 1:]
            elif list_get[len(list_get) // 2] > value:
                wei -= len(list_get) // 2 + 1
                list_get = list_get[:len(list_get) // 2]
        else:
            if list_get[len(list_get) // 2 -1] == value:
                wei -= len(list_get) // 2
                break
            elif list_get[len(list_get) // 2] == value:
                wei -= len(list_get) // 2 -1
                break
            elif list_get[len(list_get) // 2] < value:
                wei = wei
                list_get = list_get[len(list_get) // 2 +1:]
            elif list_get[len(list_get) // 2 -1] > value:
                wei -= len(list_get) // 2 +1
                list_get = list_get[:len(list_get) // 2 -1]
    else:
        raise ValueError("value not in array")
    return wei