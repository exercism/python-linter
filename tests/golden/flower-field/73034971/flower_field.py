def annotate(garden):


    #Verification 1
    group = []
    for i in garden:
        group.append(len(i))
    for i in group:
        if i == group[0]:
            continue
        else:
            raise ValueError("The board is invalid with current input.")
    #Verification 2
    for i in garden:
        for j in i:
            if j not in [" ","*"]:
                raise ValueError("The board is invalid with current input.")





    
    nb_row = len(garden)

    if nb_row == 0:
        return garden

    nb_column = len(garden[0])

    if nb_column == 0:
            return garden

    out = [["#" for _ in range(nb_column)] for _ in range(nb_row)]


    for row in range(nb_row):
        for column in range(nb_column):
            value = garden[row][column]
            if value == "*":
                out[row][column] = "*"
            else:
                #Check neighbors 

                flower_count = 0
                for x in range(-1,2):
                    for y in range(-1,2):
                        if x == 0 and y == 0:
                            continue
                        new_row = row + x
                        new_column = column + y

                        if new_row < 0 or new_row >= nb_row or new_column < 0 or new_column >= nb_column:
                            continue


                        if garden[new_row][new_column] == "*":
                            flower_count += 1
                        else:
                            continue

                if flower_count > 0:
                    out[row][column] = str(flower_count)
                else:
                    out[row][column] = " "
    out2 = []
    for i in out:
        text = ""
        for j in i:
            text += j
        out2.append(text)

    return out2
               



