def tally(rows):
    stats = {}

    def team(name):
        return stats.setdefault(name, {"MP": 0, "W": 0, "D": 0, "L": 0, "P": 0})

    for row in rows:
        home, away, outcome = row.split(";")
        home_stats, away_stats = team(home), team(away)
        home_stats["MP"] += 1
        away_stats["MP"] += 1
        if outcome == "win":
            home_stats["W"] += 1
            home_stats["P"] += 3
            away_stats["L"] += 1
        elif outcome == "loss":
            home_stats["L"] += 1
            away_stats["W"] += 1
            away_stats["P"] += 3
        else:  # draw
            home_stats["D"] += 1
            away_stats["D"] += 1
            home_stats["P"] += 1
            away_stats["P"] += 1

    table = ["{:<31}|{:>3} |{:>3} |{:>3} |{:>3} |{:>3}".format(
        "Team", "MP", "W", "D", "L", "P"
    )]
    for name in sorted(stats, key=lambda n: (-stats[n]["P"], n)):
        s = stats[name]
        table.append("{:<31}|{:>3} |{:>3} |{:>3} |{:>3} |{:>3}".format(
            name, s["MP"], s["W"], s["D"], s["L"], s["P"]
        ))
    return table
