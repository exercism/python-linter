HEADER = "Team                           | MP |  W |  D |  L |  P"


def _new_record():
    return {"MP": 0, "W": 0, "D": 0, "L": 0, "P": 0}


def tally(rows):
    standings = {}

    for row in rows:
        if not row:
            continue
        team1, team2, outcome = row.split(";")
        rec1 = standings.setdefault(team1, _new_record())
        rec2 = standings.setdefault(team2, _new_record())

        rec1["MP"] += 1
        rec2["MP"] += 1

        if outcome == "win":
            rec1["W"] += 1
            rec1["P"] += 3
            rec2["L"] += 1
        elif outcome == "loss":
            rec2["W"] += 1
            rec2["P"] += 3
            rec1["L"] += 1
        elif outcome == "draw":
            rec1["D"] += 1
            rec1["P"] += 1
            rec2["D"] += 1
            rec2["P"] += 1

    ranked = sorted(
        standings.items(),
        key=lambda item: (-item[1]["P"], item[0]),
    )

    lines = [HEADER]
    for team, stats in ranked:
        lines.append(
            f"{team:<31}| {stats['MP']:>2} | {stats['W']:>2} | "
            f"{stats['D']:>2} | {stats['L']:>2} | {stats['P']:>2}"
        )

    return lines