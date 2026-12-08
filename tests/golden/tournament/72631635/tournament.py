from collections import defaultdict


def format_row(team, mp, w, d, l, p):
    return f"{team:<31}| {mp:>2} | {w:>2} | {d:>2} | {l:>2} | {p:>2}"


def tally(rows):
    stats = defaultdict(lambda: [0, 0, 0])  # wins, draws, losses

    for row in rows:
        home, away, result = row.split(';')
        if result == 'win':
            stats[home][0] += 1
            stats[away][2] += 1
        elif result == 'loss':
            stats[home][2] += 1
            stats[away][0] += 1
        elif result == 'draw':
            stats[home][1] += 1
            stats[away][1] += 1

    def points(item):
        wins, draws, _ = item[1]
        return 3 * wins + draws

    ranked = sorted(stats.items(), key=lambda item: (-points(item), item[0]))

    table = [format_row('Team', 'MP', 'W', 'D', 'L', 'P')]
    for team, (wins, draws, losses) in ranked:
        table.append(format_row(team, wins + draws + losses, wins, draws, losses,
                                3 * wins + draws))
    return table