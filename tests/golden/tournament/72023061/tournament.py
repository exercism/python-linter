def tally(rows):
    teams = {}

    def record(team, result):
        stats = teams.setdefault(team, {"W": 0, "D": 0, "L": 0})
        stats[result] += 1

    for row in rows:
        if not row.strip():
            continue
        first, second, outcome = row.split(";")
        if outcome == "win":
            record(first, "W")
            record(second, "L")
        elif outcome == "loss":
            record(first, "L")
            record(second, "W")
        elif outcome == "draw":
            record(first, "D")
            record(second, "D")

    def points(stats):
        return stats["W"] * 3 + stats["D"]

    ranked = sorted(teams.items(), key=lambda item: (-points(item[1]), item[0]))

    def line(name, mp, w, d, l, p):
        return f"{name:<30} | {mp:>2} | {w:>2} | {d:>2} | {l:>2} | {p:>2}"

    table = [line("Team", "MP", "W", "D", "L", "P")]
    for name, stats in ranked:
        played = stats["W"] + stats["D"] + stats["L"]
        table.append(line(name, played, stats["W"], stats["D"], stats["L"], points(stats)))
    return table