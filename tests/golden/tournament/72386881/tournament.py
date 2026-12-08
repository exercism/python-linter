def tally(rows):
    pass


def tally(rows):
    """Return the standings table for a list of 'team;team;result' lines."""
    stats = {}  # team -> [won, drawn, lost]

    def record(team, index):
        stats.setdefault(team, [0, 0, 0])[index] += 1

    for row in rows:
        row = row.strip()
        if not row:
            continue

        parts = row.split(";")
        if len(parts) != 3:
            raise ValueError(f"Invalid result line: {row!r}")
        first, second, outcome = parts

        if outcome == "win":
            record(first, 0)
            record(second, 2)
        elif outcome == "loss":
            record(first, 2)
            record(second, 0)
        elif outcome == "draw":
            record(first, 1)
            record(second, 1)
        else:
            raise ValueError(f"Invalid outcome: {outcome!r}")

    def points(team):
        won, drawn, _ = stats[team]
        return 3 * won + drawn

    def line(name, played, won, drawn, lost, pts):
        return f"{name:<30} | {played:>2} | {won:>2} | {drawn:>2} | {lost:>2} | {pts:>2}"

    table = [line("Team", "MP", "W", "D", "L", "P")]
    for team in sorted(stats, key=lambda t: (-points(t), t)):
        won, drawn, lost = stats[team]
        table.append(line(team, won + drawn + lost, won, drawn, lost, points(team)))

    return table


    HE