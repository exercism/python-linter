number_dict = {0: [" _ ", "| |", "|_|", "   "], 1: ["   ", "  |", "  |", "   "], 2: [" _ ", " _|", "|_ ", "   "], 3: [" _ ", " _|", " _|", "   "], 4: ["   ", "|_|", "  |", "   "], 5: [" _ ", "|_ ", " _|", "   "], 6: [" _ ", "|_ ", "|_|", "   "], 7: [" _ ", "  |", "  |", "   "], 8: [" _ ", "|_|", "|_|", "   "], 9: [" _ ", "|_|", " _|", "   "]}

def convert(input_grid):
    if len(input_grid) % 4 != 0:
        raise ValueError("Number of input lines is not a multiple of four")
    for row in input_grid:
        if len(row) % 3 != 0:
            raise ValueError("Number of input columns is not a multiple of three")
    #if len(input_grid[0]) % 3 != 0:
        

    #return input_grid
    sorted_input_grid = []
    temp_input_grid_list = []
    for row_key, row in enumerate(input_grid):
        #temp_input_grid_list = []
        input_grid_count = row_key + 1
        temp_input_grid_list.append(row)
        if input_grid_count % 4 == 0:
            sorted_input_grid.append(temp_input_grid_list)
            temp_input_grid_list = []

    #return sorted_input_grid
    final_return_list = []

    for sorted_input_grid_element in sorted_input_grid:
        temp_dict = {}
        for row_key, row in enumerate(sorted_input_grid_element):
            temp_list = []
            temp_column_list = []
            for column_key, column in enumerate(row):
                count = column_key + 1
                temp_column_list.append(column)
                if count % 3 == 0:
                    temp_list.append("".join(temp_column_list))
                    temp_column_list = []
            temp_dict[row_key] = temp_list
    
        #return temp_dict
        #"""
        dict_value_len = len(temp_dict[0])
        
        final_list = []
        for key in range(dict_value_len):
            temp_list = [temp_dict[0][key], temp_dict[1][key], temp_dict[2][key], temp_dict[3][key]]
            final_list.append(temp_list)
    
        #return final_list
        #"""
        #"""
        temp_final_return_list = []
        
        for char in final_list:
            for key, value in number_dict.items():
                if char == value:
                    temp_final_return_list.append(str(key))
                    break
                if key == 9:
                    temp_final_return_list.append("?")
    
        final_return_list.append("".join(temp_final_return_list))
    #"""

    return ",".join(final_return_list)
            
            
    #pass

