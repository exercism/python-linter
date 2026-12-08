def find(search_list:list[int], value:int) -> int:
    index=0
    try:
        while len(search_list) > 0:
            new_index = len(search_list) // 2
            test_value = search_list[new_index]
          
            if test_value == value:
                return new_index + index

            if len(search_list) < 2:
                break

            # search value is greater than test so take bottom half of array
            if test_value > value:
                search_list = search_list[:new_index:]
            else:
                search_list = search_list[new_index::]
                index += new_index
        
    except ArrayIndex as e:
        raise ValueError("value not in array")

    raise ValueError("value not in array")
