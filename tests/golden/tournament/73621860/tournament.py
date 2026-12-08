
def tally(rows):
    teams = {}

    for row in rows:
        if not row.strip():
            continue

        team1, team2, result = row.split(";")

        # Add teams if they don't already exist
        for team in (team1, team2):
            if team not in teams:
                teams[team] = {
                    "MP": 0,
                    "W": 0,
                    "D": 0,
                    "L": 0,
                    "P": 0
                }

        # Both teams played one match
        teams[team1]["MP"] += 1
        teams[team2]["MP"] += 1

        if result == "win":
            teams[team1]["W"] += 1
            teams[team1]["P"] += 3
            teams[team2]["L"] += 1

        elif result == "loss":
            teams[team1]["L"] += 1
            teams[team2]["W"] += 1
            teams[team2]["P"] += 3

        elif result == "draw":
            teams[team1]["D"] += 1
            teams[team2]["D"] += 1
            teams[team1]["P"] += 1
            teams[team2]["P"] += 1

    # Sort by points (descending), then team name
    sorted_teams = sorted(
        teams.items(),
        key=lambda item: (-item[1]["P"], item[0])
    )

    # Create the table
    result = ["Team                           | MP |  W |  D |  L |  P"]

    for team, stats in sorted_teams:
        result.append(
            f"{team:<30} |"
            f"{stats['MP']:>3} |"
            f"{stats['W']:>3} |"
            f"{stats['D']:>3} |"
            f"{stats['L']:>3} |"
            f"{stats['P']:>3}"
        )

    return result
