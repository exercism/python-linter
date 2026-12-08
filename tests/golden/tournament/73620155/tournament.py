def tally(rows):
    # team -> (mp, w, d, l)
    table: dict[str, tuple[int, int, int, int]] = {}

    def add(team: str, mp=0, w=0, d=0, l=0) -> None:
        m, ww, dd, ll = table.get(team, (0, 0, 0, 0))
        table[team] = (m + mp, ww + w, dd + d, ll + l)

    for line in rows:
        line = line.strip()
        if not line:
            continue

        parts = [p.strip() for p in line.split(";")]
        if len(parts) != 3:
            raise ValueError(f"非法行：{line!r}")

        a, b, result = parts
        if result not in ("win", "loss", "draw"):
            raise ValueError(f"未知结果：{result!r}")

        add(a, mp=1)
        add(b, mp=1)
        if result == "draw":
            add(a, d=1)
            add(b, d=1)
        elif result == "win":
            add(a, w=1)
            add(b, l=1)
        else:                       # loss：后面的队伍赢了
            add(a, l=1)
            add(b, w=1)

    def points(stats):              # stats = (mp, w, d, l)
        return stats[1] * 3 + stats[2]

    ordered = sorted(table.items(), key=lambda kv: (-points(kv[1]), kv[0]))

    out = [f"Team                           | MP |  W |  D |  L |  P"]
    for team, stats in ordered:
        mp, w, d, l = stats
        out.append(
            f"{team:<30} | {mp:>2} | {w:>2} | {d:>2} | {l:>2} | {points(stats):>2}"
        )
    return out
