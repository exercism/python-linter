"""Tally the results of a small football competition."""

POINTS = {"win": 3, "draw": 1, "loss": 0}
OPPOSITE = {"win": "loss", "loss": "win", "draw": "draw"}
HEADER = ("Team", "MP", "W", "D", "L", "P")


def record(stats, team, outcome):
    """Add one match outcome (win, draw or loss) to a team's record."""
    entry = stats.setdefault(team, {"win": 0, "draw": 0, "loss": 0})
    entry[outcome] += 1


def format_row(team, matches, wins, draws, losses, points):
    """Return one table line with the columns aligned."""
    return (
        f"{team:<30} | {matches:>2} | {wins:>2} | "
        f"{draws:>2} | {losses:>2} | {points:>2}"
    )


def tally(rows):
    """Return the standings table, as a list of lines, for the given results."""
    stats = {}
    for row in rows:
        if not row.strip():
            continue
        team_one, team_two, outcome = row.strip().split(";")
        record(stats, team_one, outcome)
        record(stats, team_two, OPPOSITE[outcome])

    table = []
    for team, entry in stats.items():
        points = sum(POINTS[kind] * count for kind, count in entry.items())
        table.append((team, entry, points))

    # Points descending, then team name ascending
    table.sort(key=lambda item: (-item[2], item[0]))

    lines = [format_row(*HEADER)]
    for team, entry, points in table:
        matches = sum(entry.values())
        lines.append(
            format_row(
                team, matches, entry["win"], entry["draw"], entry["loss"], points
            )
        )
    return lines