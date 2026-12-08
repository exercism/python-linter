import re
def annotate(garden):
    if len(garden) == 0:
        return garden
    regex = r'[^\s\*]'
    garden_string = ''.join(garden)
    if re.search(regex, garden_string):
        raise ValueError('The board is invalid with current input.')
    garden_map = {}
    marked_garden = []
    direction_adjustments = [
        (0, -1), # Left
        (0, 1), # Right
        (-1, 0), # Up
        (1, 0), # Down
        (-1, -1), # Upper Left Diag
        (-1, 1), # Upper Right Diag
        (1, -1), # Lower Left Diag
        (1, 1) # Lower Right Diag
    ]
    row_length = len(garden[0])
    count = 0
    for row in garden:
        garden_map[count] = []
        if len(row) != row_length:
            raise ValueError('The board is invalid with current input.')
        for plot in row:
            flower_list = garden_map[count]
            flower_list.append(plot)
        count += 1
    
    for row, line in garden_map.items():
        mapped_row = ''
        for column in range(len(line)):
            if garden_map[row][column] == '*':
                mapped_row += '*'
            else:
                flower_count = 0
                for direction in direction_adjustments:
                    t_row = row + direction[0]
                    t_col = column + direction[1]
                    if (t_row < 0) or (t_col < 0):
                        continue
                    try:
                        if garden_map[t_row][t_col] == '*':
                            flower_count += 1
                    except (KeyError, IndexError):
                        pass
                char = str(flower_count) if flower_count > 0 else ' '
                mapped_row += char
        marked_garden.append(mapped_row)        

    return marked_garden