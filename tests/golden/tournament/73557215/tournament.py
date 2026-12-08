"""
Transform input of game results into a table
"""

def tally(rows):
    """
    Function to transform list of game results into a table
    """
    table = ["Team                           | MP |  W |  D |  L |  P"]
    if not rows:
        return table
    mp = {}
    for row in rows:
        game_res = row.split(";")
        win, draw, loss = 0, 0, 0
        if game_res[-1] == "win":
            win = 1
            pt = 3
        elif game_res[-1] == "loss":
            loss = 1
            pt = 0
        else:
            draw = 1
            pt = 1
        team_score = {"W": win, "D": draw, "L": loss, "P": pt, "MP": 1}
        if game_res[0] not in mp.keys():
            mp[game_res[0]] = team_score
        else:
            mp[game_res[0]]["W"] += win
            mp[game_res[0]]["D"] += draw
            mp[game_res[0]]["L"] += loss
            mp[game_res[0]]["P"] += pt
            mp[game_res[0]]["MP"] += 1
        # 2nd team
        team_score_cp = team_score.copy()
        loss = team_score["W"]
        win = team_score_cp["W"] = team_score["L"]
        team_score_cp["L"] = loss
        if loss:
            pt = 0
        elif not draw:
            pt = 3
        team_score_cp["P"] = pt
        if game_res[1] not in mp.keys():
            mp[game_res[1]] = team_score_cp
        else:
            mp[game_res[1]]["W"] += win
            mp[game_res[1]]["D"] += draw
            mp[game_res[1]]["L"] += loss
            mp[game_res[1]]["P"] += pt
            mp[game_res[1]]["MP"] += 1
    sorted_mp = dict(sorted(mp.items(), key=lambda item: (- item[1]['P'], item[0])))
    
    splitter_pos = len(table[0].split("|")[0])
    output = []
    for team in sorted_mp.keys():
        space_count = splitter_pos - len(team)
        append_spaces = " " * space_count
        output_row = (
            team 
            + append_spaces 
            + "|" 
            + str(mp[team]["MP"]).rjust(3).ljust(4)
            + "|"
            + str(mp[team]["W"]).rjust(3).ljust(4)
            + "|"
            + str(mp[team]["D"]).rjust(3).ljust(4)
            + "|"
            + str(mp[team]["L"]).rjust(3).ljust(4)
            + "|"
            + str(mp[team]["P"]).rjust(3)
        )
        output_row = output_row.replace("\xa0", " ")
        output.append(
            output_row
        )
    return table + output
    
    
